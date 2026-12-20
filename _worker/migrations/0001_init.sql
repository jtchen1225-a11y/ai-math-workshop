-- AI Math Workshop V1.0 Online Full-Stack D1 Schema
CREATE TABLE IF NOT EXISTS session_settings (
  id INTEGER PRIMARY KEY CHECK (id = 1),
  session_code TEXT NOT NULL DEFAULT 'V1.0_正式場次',
  organizer_name TEXT NOT NULL DEFAULT '教師專業發展工作坊（通用正式版）',
  workshop_date TEXT NOT NULL DEFAULT '',
  venue_name TEXT NOT NULL DEFAULT '',
  facilitator_name TEXT NOT NULL DEFAULT '',
  implementation_mode TEXT NOT NULL DEFAULT '在線',
  open_form_a INTEGER NOT NULL DEFAULT 1,
  open_form_b INTEGER NOT NULL DEFAULT 1,
  open_form_c INTEGER NOT NULL DEFAULT 1,
  open_form_d INTEGER NOT NULL DEFAULT 1,
  updated_at TEXT NOT NULL DEFAULT ''
);

INSERT OR IGNORE INTO session_settings (
  id, session_code, organizer_name, workshop_date, venue_name, facilitator_name, implementation_mode,
  open_form_a, open_form_b, open_form_c, open_form_d, updated_at
) VALUES (
  1, 'V1.0_正式場次', '教師專業發展工作坊（通用正式版）', '2026-12-20', '多媒體教研室', '', '在線',
  1, 1, 1, 1, '2026-12-20T00:00:00Z'
);

-- Individual participant submissions: FORM_A (前評), FORM_B (離堂任務), FORM_C (獨立數學短題 M01), FORM_D (兩星期遷移)
-- Deduplicated by (session_code, participant_id, form_type) via is_latest = 1 while preserving revision history!
CREATE TABLE IF NOT EXISTS participant_submissions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  session_code TEXT NOT NULL,
  participant_id TEXT NOT NULL,
  group_code TEXT NOT NULL DEFAULT '待分配',
  form_type TEXT NOT NULL,
  payload_json TEXT NOT NULL,
  is_latest INTEGER NOT NULL DEFAULT 1,
  grading_json TEXT NOT NULL DEFAULT '{}',
  graded_at TEXT NOT NULL DEFAULT '',
  submitted_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_part_sub_lookup
  ON participant_submissions (session_code, participant_id, form_type, is_latest);

-- Group evaluations: SELF (A18 小組自評), PEER (A17 同儕互評), FACILITATOR (B02 導師正式評分), CLINIC (A10 錯誤診所18分計分)
CREATE TABLE IF NOT EXISTS group_evaluations (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  session_code TEXT NOT NULL,
  eval_type TEXT NOT NULL,
  target_group TEXT NOT NULL,
  evaluator_group TEXT NOT NULL DEFAULT '',
  scores_json TEXT NOT NULL,
  has_pending INTEGER NOT NULL DEFAULT 0,
  total_score INTEGER,
  math_gate TEXT NOT NULL DEFAULT '待核',
  notes_json TEXT NOT NULL DEFAULT '{}',
  is_latest INTEGER NOT NULL DEFAULT 1,
  submitted_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_grp_eval_lookup
  ON group_evaluations (session_code, eval_type, target_group, is_latest);
