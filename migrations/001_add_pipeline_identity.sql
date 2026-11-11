BEGIN;

ALTER TABLE pipeline_runs
ADD COLUMN pipeline_id INTEGER,
ADD COLUMN pipeline_name TEXT;

UPDATE pipeline_runs
SET
    pipeline_id = 1,
    pipeline_name = 'Pipeline-Failure-Analyzer';

ALTER TABLE pipeline_runs
ALTER COLUMN pipeline_id SET NOT NULL,
ALTER COLUMN pipeline_name SET NOT NULL;

COMMIT;