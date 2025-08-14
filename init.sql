-- 初始化数据库脚本
-- 这个脚本会在PostgreSQL容器首次启动时执行

-- 确保数据库存在
CREATE DATABASE IF NOT EXISTS scriptvoice;

-- 切换到目标数据库
\c scriptvoice;

-- 创建扩展（如果需要）
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 插入一些初始数据（可选）
-- 这里可以添加默认的语音模板、情绪类型等

-- 创建初始管理员用户（可选）
-- INSERT INTO users (username, email, password_hash, subscription_type) 
-- VALUES ('admin', 'admin@example.com', '$2b$12$...hash...', 'enterprise');

-- 输出完成信息
SELECT 'Database initialization completed!' as status;
