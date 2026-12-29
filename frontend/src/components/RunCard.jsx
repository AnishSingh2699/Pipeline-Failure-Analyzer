import { motion } from "motion/react";
import {
  CircleCheck,
  CircleX,
  Clock3,
  CircleHelp,
  GitBranch,
} from "lucide-react";

function RunCard({ run, selected, onSelect, index }) {
  const result = (run.result || run.state || "unknown")
    .toLowerCase()
    .replace(/[\s_-]/g, "");

  const statusClass =
    result === "failed"
      ? "failed"
      : result === "succeeded"
        ? "succeeded"
        : result === "inprogress"
          ? "in-progress"
          : "unknown";

  const StatusIcon =
    statusClass === "failed"
      ? CircleX
      : statusClass === "succeeded"
        ? CircleCheck
        : statusClass === "in-progress"
          ? Clock3
          : CircleHelp;

  return (
    <motion.div
      className={`run-card ${selected ? "selected" : ""}`}
      onClick={onSelect}
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{
        duration: 0.25,
        delay: index * 0.05,
      }}
      whileHover={{ y: -3 }}
      whileTap={{ scale: 0.99 }}
    >
      <div className="run-card-header">
        <div className="run-icon">
          <GitBranch size={18} />
        </div>

        <span className={`run-status ${statusClass}`}>
          <StatusIcon size={13} />
          {run.result || run.state || "Unknown"}
        </span>
      </div>

      <h3>{run.name}</h3>

      <div className="run-details">
        <p>
          <span>Run ID</span>
          <strong>{run.id}</strong>
        </p>

        <p>
          <span>Execution state</span>
          <strong>{run.state || "Unknown"}</strong>
        </p>
      </div>

      <div className="run-card-footer">
        {selected ? (
          <span className="selected-label">
            <CircleCheck size={14} />
            SELECTED
          </span>
        ) : (
          <span>Select this run</span>
        )}
      </div>
    </motion.div>
  );
}

export default RunCard;
