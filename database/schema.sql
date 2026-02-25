
-- AI Parallel Timeline Simulator Database Schema
-- MySQL 8.0+

CREATE DATABASE IF NOT EXISTS ai_timeline_simulator CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE ai_timeline_simulator;

-- Users table
CREATE TABLE users (
    id CHAR(36) PRIMARY KEY,
    username VARCHAR(255) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Decisions table
CREATE TABLE decisions (
    id CHAR(36) PRIMARY KEY,
    user_id CHAR(36) NOT NULL,
    content TEXT NOT NULL,
    age INT,
    city VARCHAR(255),
    personality TEXT,
    risk_preference INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Timelines table
CREATE TABLE timelines (
    id CHAR(36) PRIMARY KEY,
    decision_id CHAR(36) NOT NULL,
    success_probability DECIMAL(5,2),
    collapse_probability DECIMAL(5,2),
    summary TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (decision_id) REFERENCES decisions(id) ON DELETE CASCADE
);

-- Branches table
CREATE TABLE branches (
    id CHAR(36) PRIMARY KEY,
    timeline_id CHAR(36) NOT NULL,
    branch_type ENUM('normal', 'worst', 'best') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (timeline_id) REFERENCES timelines(id) ON DELETE CASCADE
);

-- Timeline states table
CREATE TABLE timeline_states (
    id CHAR(36) PRIMARY KEY,
    timeline_id CHAR(36) NOT NULL,
    branch_type ENUM('normal', 'worst', 'best') NOT NULL,
    time_point ENUM('initial', '1m', '1y', '3y', '5y', '10y') NOT NULL,
    state_json JSON NOT NULL,
    narrative_text TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (timeline_id) REFERENCES timelines(id) ON DELETE CASCADE
);

-- Memory entries table (for memory system)
CREATE TABLE memory_entries (
    id CHAR(36) PRIMARY KEY,
    user_id CHAR(36),
    memory_type ENUM('short_term', 'long_term', 'episodic', 'semantic') NOT NULL,
    content JSON NOT NULL,
    importance_score DECIMAL(3,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Agent interactions table (for multi-agent system)
CREATE TABLE agent_interactions (
    id CHAR(36) PRIMARY KEY,
    simulation_id CHAR(36) NOT NULL,
    agent_from VARCHAR(255) NOT NULL,
    agent_to VARCHAR(255) NOT NULL,
    message_type VARCHAR(255) NOT NULL,
    content JSON NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Simulation metrics table
CREATE TABLE simulation_metrics (
    id CHAR(36) PRIMARY KEY,
    timeline_id CHAR(36) NOT NULL,
    logical_consistency_score DECIMAL(3,2),
    causal_coherence_score DECIMAL(3,2),
    narrative_quality_score DECIMAL(3,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (timeline_id) REFERENCES timelines(id) ON DELETE CASCADE
);

-- Indexes for performance
CREATE INDEX idx_decisions_user_id ON decisions(user_id);
CREATE INDEX idx_timelines_decision_id ON timelines(decision_id);
CREATE INDEX idx_branches_timeline_id ON branches(timeline_id);
CREATE INDEX idx_timeline_states_timeline_id ON timeline_states(timeline_id);
CREATE INDEX idx_timeline_states_branch_type ON timeline_states(branch_type);
CREATE INDEX idx_memory_entries_user_id ON memory_entries(user_id);
CREATE INDEX idx_agent_interactions_simulation_id ON agent_interactions(simulation_id);
