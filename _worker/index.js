const TEACHER_KEYS = new Set(['cdsj5', 'CDSJ5', '2026', 'aimath', 'aimath2026']);
const VALID_PARTICIPANTS = new Set(
  Array.from({ length: 30 }, (_, i) => 'T' + String(i + 1).padStart(2, '0'))
);
const VALID_GROUPS = new Set(['G01', 'G02', 'G03', 'G04', 'G05', 'G06', '待分配']);
const VALID_FORMS = new Set(['FORM_A', 'FORM_B', 'FORM_C', 'FORM_D']);
const VALID_EVAL_TYPES = new Set(['SELF', 'PEER', 'FACILITATOR', 'CLINIC']);

function jsonResponse(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'Cache-Control': 'no-store',
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET, POST, DELETE, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type, X-Teacher-Key'
    }
  });
}

function checkTeacherAuth(request, url) {
  const key = (request.headers.get('X-Teacher-Key') || url.searchParams.get('key') || '').trim();
  return TEACHER_KEYS.has(key);
}

function normalizeParticipantId(raw) {
  const s = String(raw || '').trim().toUpperCase();
  if (VALID_PARTICIPANTS.has(s)) return s;
  const m = s.match(/^T?(\d{1,2})$/);
  if (m) {
    const n = Number(m[1]);
    if (n >= 1 && n <= 30) return 'T' + String(n).padStart(2, '0');
  }
  return '';
}

function normalizeGroupCode(raw) {
  const s = String(raw || '').trim().toUpperCase();
  if (VALID_GROUPS.has(s)) return s;
  if (raw === '待分配') return '待分配';
  const m = s.match(/^G?0?([1-6])$/);
  if (m) return 'G0' + m[1];
  return '待分配';
}

async function getActiveSession(env) {
  const row = await env.DB.prepare(`SELECT * FROM session_settings WHERE id = 1`).first();
  if (!row) {
    return {
      sessionCode: 'V1.0_正式場次',
      organizerName: '教師專業發展工作坊（通用正式版）',
      workshopDate: '',
      venueName: '',
      facilitatorName: '',
      implementationMode: '在線',
      openFormA: true,
      openFormB: true,
      openFormC: true,
      openFormD: true,
      updatedAt: ''
    };
  }
  return {
    sessionCode: row.session_code,
    organizerName: row.organizer_name,
    workshopDate: row.workshop_date,
    venueName: row.venue_name,
    facilitatorName: row.facilitator_name,
    implementationMode: row.implementation_mode,
    openFormA: Boolean(row.open_form_a),
    openFormB: Boolean(row.open_form_b),
    openFormC: Boolean(row.open_form_c),
    openFormD: Boolean(row.open_form_d),
    updatedAt: row.updated_at
  };
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (request.method === 'OPTIONS') {
      return jsonResponse({ ok: true });
    }

    if (url.pathname === '/api/health') {
      const sess = await getActiveSession(env);
      return jsonResponse({
        ok: true,
        service: 'ai-math-workshop',
        sessionCode: sess.sessionCode,
        timestamp: new Date().toISOString()
      });
    }

    // 1. Public GET / Protected POST for Session Configuration
    if (url.pathname === '/api/session') {
      if (request.method === 'GET') {
        const sess = await getActiveSession(env);
        return jsonResponse({ ok: true, session: sess });
      }
      if (request.method === 'POST') {
        if (!checkTeacherAuth(request, url)) {
          return jsonResponse({ ok: false, error: '導師通行碼不正確（預設通行碼：cdsj5 或 2026）' }, 401);
        }
        try {
          const body = await request.json();
          const cur = await getActiveSession(env);
          const sessionCode = String(body.sessionCode ?? cur.sessionCode).trim().slice(0, 50) || 'V1.0_正式場次';
          const organizerName = String(body.organizerName ?? cur.organizerName).trim().slice(0, 80) || '教師專業發展工作坊（通用正式版）';
          const workshopDate = String(body.workshopDate ?? cur.workshopDate).trim().slice(0, 30);
          const venueName = String(body.venueName ?? cur.venueName).trim().slice(0, 60);
          const facilitatorName = String(body.facilitatorName ?? cur.facilitatorName).trim().slice(0, 40);
          const modeRaw = String(body.implementationMode ?? cur.implementationMode).trim();
          const implementationMode = ['在線', '混合', '全離線'].includes(modeRaw) ? modeRaw : '在線';
          const openFormA = (body.openFormA ?? cur.openFormA) ? 1 : 0;
          const openFormB = (body.openFormB ?? cur.openFormB) ? 1 : 0;
          const openFormC = (body.openFormC ?? cur.openFormC) ? 1 : 0;
          const openFormD = (body.openFormD ?? cur.openFormD) ? 1 : 0;
          const updatedAt = new Date().toISOString();

          await env.DB.prepare(
            `UPDATE session_settings SET
              session_code = ?, organizer_name = ?, workshop_date = ?, venue_name = ?,
              facilitator_name = ?, implementation_mode = ?,
              open_form_a = ?, open_form_b = ?, open_form_c = ?, open_form_d = ?, updated_at = ?
             WHERE id = 1`
          )
            .bind(
              sessionCode, organizerName, workshopDate, venueName,
              facilitatorName, implementationMode,
              openFormA, openFormB, openFormC, openFormD, updatedAt
            )
            .run();

          const updated = await getActiveSession(env);
          return jsonResponse({ ok: true, session: updated });
        } catch (err) {
          return jsonResponse({ ok: false, error: String(err.message || err) }, 400);
        }
      }
    }

    // 2. Participant Form Submission (FORM_A, FORM_B, FORM_C, FORM_D)
    // Note: Per 11_電子表單題目配置, answers & scores are NEVER auto-revealed to participants!
    if (url.pathname === '/api/forms/submit' && request.method === 'POST') {
      try {
        const body = await request.json();
        const sess = await getActiveSession(env);
        const sessionCode = String(body.sessionCode || sess.sessionCode).trim().slice(0, 50);
        const participantId = normalizeParticipantId(body.participantId);
        if (!participantId) {
          return jsonResponse({ ok: false, error: '請選擇有效的學員編號（T01–T30）' }, 400);
        }
        const groupCode = normalizeGroupCode(body.groupCode);
        const formType = String(body.formType || '').trim().toUpperCase();
        if (!VALID_FORMS.has(formType)) {
          return jsonResponse({ ok: false, error: '不支援的表單類型' }, 400);
        }

        if (formType === 'FORM_A' && !sess.openFormA) return jsonResponse({ ok: false, error: '表單 A 目前尚未開放收件' }, 403);
        if (formType === 'FORM_B' && !sess.openFormB) return jsonResponse({ ok: false, error: '表單 B（個人離堂任務）目前尚未開放收件' }, 403);
        if (formType === 'FORM_C' && !sess.openFormC) return jsonResponse({ ok: false, error: '表單 C（獨立數學短題）目前尚未開放收件' }, 403);
        if (formType === 'FORM_D' && !sess.openFormD) return jsonResponse({ ok: false, error: '表單 D（兩星期教學遷移）目前尚未開放收件' }, 403);

        const payload = body.payload && typeof body.payload === 'object' ? body.payload : {};
        const submittedAt = new Date().toISOString();

        // Mark older submissions of same (session_code, participant_id, form_type) as is_latest = 0 (preserve history!)
        await env.DB.prepare(
          `UPDATE participant_submissions SET is_latest = 0
           WHERE session_code = ? AND participant_id = ? AND form_type = ? AND is_latest = 1`
        )
          .bind(sessionCode, participantId, formType)
          .run();

        const res = await env.DB.prepare(
          `INSERT INTO participant_submissions (
            session_code, participant_id, group_code, form_type, payload_json, is_latest, submitted_at
          ) VALUES (?, ?, ?, ?, ?, 1, ?)`
        )
          .bind(sessionCode, participantId, groupCode, formType, JSON.stringify(payload), submittedAt)
          .run();

        return jsonResponse({
          ok: true,
          id: res.meta?.last_row_id || null,
          sessionCode,
          participantId,
          groupCode,
          formType,
          submittedAt
        });
      } catch (err) {
        return jsonResponse({ ok: false, error: String(err.message || err) }, 400);
      }
    }

    // 3. Group Rubric / Clinic Submission (SELF, PEER, FACILITATOR, CLINIC)
    if (url.pathname === '/api/groups/submit' && request.method === 'POST') {
      try {
        const body = await request.json();
        const sess = await getActiveSession(env);
        const sessionCode = String(body.sessionCode || sess.sessionCode).trim().slice(0, 50);
        const evalType = String(body.evalType || '').trim().toUpperCase();
        if (!VALID_EVAL_TYPES.has(evalType)) {
          return jsonResponse({ ok: false, error: '不支援的小組評議類型' }, 400);
        }
        if (evalType === 'FACILITATOR' && !checkTeacherAuth(request, url)) {
          return jsonResponse({ ok: false, error: '提交「導師正式評分（B02）」需輸入導師通行碼' }, 401);
        }

        const targetGroup = normalizeGroupCode(body.targetGroup);
        if (targetGroup === '待分配') {
          return jsonResponse({ ok: false, error: '請選擇受評組別（G01–G06）' }, 400);
        }
        const evaluatorGroup = body.evaluatorGroup ? normalizeGroupCode(body.evaluatorGroup) : '';
        const scores = body.scores && typeof body.scores === 'object' ? body.scores : {};
        const hasPending = body.hasPending ? 1 : 0;
        // Per Errata E04: if hasPending is true, official total_score MUST be null!
        const totalScore = hasPending ? null : (Number.isFinite(Number(body.totalScore)) ? Math.round(Number(body.totalScore)) : 0);
        const gateRaw = String(body.mathGate || '待核').trim();
        const mathGate = ['已通過', '待核', '未通過'].includes(gateRaw) ? gateRaw : '待核';
        const notes = body.notes && typeof body.notes === 'object' ? body.notes : {};
        const submittedAt = new Date().toISOString();

        if (evalType === 'PEER') {
          await env.DB.prepare(
            `UPDATE group_evaluations SET is_latest = 0
             WHERE session_code = ? AND eval_type = 'PEER' AND target_group = ? AND evaluator_group = ? AND is_latest = 1`
          )
            .bind(sessionCode, targetGroup, evaluatorGroup)
            .run();
        } else {
          await env.DB.prepare(
            `UPDATE group_evaluations SET is_latest = 0
             WHERE session_code = ? AND eval_type = ? AND target_group = ? AND is_latest = 1`
          )
            .bind(sessionCode, evalType, targetGroup)
            .run();
        }

        const res = await env.DB.prepare(
          `INSERT INTO group_evaluations (
            session_code, eval_type, target_group, evaluator_group, scores_json,
            has_pending, total_score, math_gate, notes_json, is_latest, submitted_at
          ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)`
        )
          .bind(
            sessionCode, evalType, targetGroup, evaluatorGroup, JSON.stringify(scores),
            hasPending, totalScore, mathGate, JSON.stringify(notes), submittedAt
          )
          .run();

        return jsonResponse({
          ok: true,
          id: res.meta?.last_row_id || null,
          sessionCode,
          evalType,
          targetGroup,
          hasPending: Boolean(hasPending),
          totalScore,
          mathGate,
          submittedAt
        });
      } catch (err) {
        return jsonResponse({ ok: false, error: String(err.message || err) }, 400);
      }
    }

    // 4. Facilitator Dashboard Overview & Raw Records (GET /api/admin/dashboard)
    if (url.pathname === '/api/admin/dashboard' && request.method === 'GET') {
      if (!checkTeacherAuth(request, url)) {
        return jsonResponse({ ok: false, error: '導師通行碼不正確' }, 401);
      }
      try {
        const sess = await getActiveSession(env);
        const sessionCode = (url.searchParams.get('session') || sess.sessionCode).trim();

        const partRes = await env.DB.prepare(
          `SELECT * FROM participant_submissions WHERE session_code = ? AND is_latest = 1 ORDER BY participant_id, form_type`
        ).bind(sessionCode).all();

        const grpRes = await env.DB.prepare(
          `SELECT * FROM group_evaluations WHERE session_code = ? AND is_latest = 1 ORDER BY target_group, eval_type`
        ).bind(sessionCode).all();

        const sessionsRes = await env.DB.prepare(
          `SELECT DISTINCT session_code FROM (
             SELECT session_code FROM session_settings
             UNION SELECT session_code FROM participant_submissions
             UNION SELECT session_code FROM group_evaluations
           ) ORDER BY session_code`
        ).all();

        return jsonResponse({
          ok: true,
          activeSession: sess,
          queriedSession: sessionCode,
          sessions: (sessionsRes.results || []).map((r) => r.session_code),
          participantSubmissions: (partRes.results || []).map((r) => ({
            id: r.id,
            participantId: r.participant_id,
            groupCode: r.group_code,
            formType: r.form_type,
            payload: JSON.parse(r.payload_json || '{}'),
            grading: JSON.parse(r.grading_json || '{}'),
            gradedAt: r.graded_at,
            submittedAt: r.submitted_at
          })),
          groupEvaluations: (grpRes.results || []).map((r) => ({
            id: r.id,
            evalType: r.eval_type,
            targetGroup: r.target_group,
            evaluatorGroup: r.evaluator_group,
            scores: JSON.parse(r.scores_json || '{}'),
            hasPending: Boolean(r.has_pending),
            totalScore: r.total_score,
            mathGate: r.math_gate,
            notes: JSON.parse(r.notes_json || '{}'),
            submittedAt: r.submitted_at
          }))
        });
      } catch (err) {
        return jsonResponse({ ok: false, error: String(err.message || err) }, 500);
      }
    }

    // 5. Facilitator Rubric Grading for Individual Submissions B04 (POST /api/admin/grade)
    if (url.pathname === '/api/admin/grade' && request.method === 'POST') {
      if (!checkTeacherAuth(request, url)) {
        return jsonResponse({ ok: false, error: '導師通行碼不正確' }, 401);
      }
      try {
        const body = await request.json();
        const subId = Number(body.submissionId);
        if (!Number.isFinite(subId)) {
          return jsonResponse({ ok: false, error: '無效的提交紀錄 ID' }, 400);
        }
        const grading = body.grading && typeof body.grading === 'object' ? body.grading : {};
        const gradedAt = new Date().toISOString();
        await env.DB.prepare(
          `UPDATE participant_submissions SET grading_json = ?, graded_at = ? WHERE id = ?`
        )
          .bind(JSON.stringify(grading), gradedAt, subId)
          .run();
        return jsonResponse({ ok: true, submissionId: subId, gradedAt });
      } catch (err) {
        return jsonResponse({ ok: false, error: String(err.message || err) }, 400);
      }
    }

    // Static Asset Fallback
    if (env.ASSETS) {
      return env.ASSETS.fetch(request);
    }
    return new Response('Not Found', { status: 404 });
  }
};
