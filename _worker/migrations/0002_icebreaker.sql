-- 20-Minute Pre-Workshop Cloud Icebreaker Game Responses
CREATE TABLE IF NOT EXISTS icebreaker_responses (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  session_code TEXT NOT NULL,
  participant_id TEXT NOT NULL,
  group_code TEXT NOT NULL DEFAULT '待分配',
  nickname TEXT NOT NULL DEFAULT '',
  mood_choice TEXT NOT NULL DEFAULT '',
  pain_choice TEXT NOT NULL DEFAULT '',
  wall_message TEXT NOT NULL DEFAULT '',
  quiz_answers_json TEXT NOT NULL DEFAULT '{}',
  quiz_score INTEGER NOT NULL DEFAULT 0,
  correct_count INTEGER NOT NULL DEFAULT 0,
  team_slogan TEXT NOT NULL DEFAULT '',
  is_latest INTEGER NOT NULL DEFAULT 1,
  submitted_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_icebreaker_lookup
  ON icebreaker_responses (session_code, participant_id, is_latest);
