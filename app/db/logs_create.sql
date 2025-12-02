CREATE TABLE IF NOT EXISTS logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category_id INT,
    activity_id INT,
    description TEXT,
    attachments TEXT
);
