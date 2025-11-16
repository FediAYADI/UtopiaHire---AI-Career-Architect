-- UtopiaHire Database Schema
-- PostgreSQL database setup script

-- Create database (run this separately as superuser)
-- CREATE DATABASE utopiahire;

-- Connect to database
-- \c utopiahire;

-- Jobs table
CREATE TABLE IF NOT EXISTS jobs (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    company VARCHAR(255) NOT NULL,
    location VARCHAR(255) NOT NULL,
    type VARCHAR(50) NOT NULL,
    description TEXT NOT NULL,
    salary VARCHAR(100),
    skills JSONB DEFAULT '[]'::jsonb,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create index for faster searches
CREATE INDEX IF NOT EXISTS idx_jobs_title ON jobs(title);
CREATE INDEX IF NOT EXISTS idx_jobs_company ON jobs(company);
CREATE INDEX IF NOT EXISTS idx_jobs_location ON jobs(location);
CREATE INDEX IF NOT EXISTS idx_jobs_type ON jobs(type);

-- Applications/Contact messages table
CREATE TABLE IF NOT EXISTS applications (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL,
    subject VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create index for applications
CREATE INDEX IF NOT EXISTS idx_applications_email ON applications(email);
CREATE INDEX IF NOT EXISTS idx_applications_status ON applications(status);

-- Function to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Trigger to auto-update updated_at
CREATE TRIGGER update_jobs_updated_at BEFORE UPDATE ON jobs
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_applications_updated_at BEFORE UPDATE ON applications
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Insert sample jobs for testing
INSERT INTO jobs (title, company, location, type, description, salary, skills) VALUES
('Senior Full Stack Developer', 'TechVenture Inc.', 'San Francisco, CA • Remote', 'Full-time', 
 'Join our innovative team to build next-generation web applications. We are looking for a senior developer with 5+ years of experience in modern JavaScript frameworks.',
 '$120k - $160k', 
 '["JavaScript", "React", "Node.js", "AWS"]'::jsonb),

('Machine Learning Engineer', 'AI Solutions Corp', 'New York, NY', 'Full-time',
 'Develop cutting-edge ML models for our product recommendation system. Work with a world-class team of data scientists and engineers.',
 '$150k - $200k',
 '["Python", "TensorFlow", "PyTorch", "MLOps"]'::jsonb),

('Product Designer', 'CreativeStudio', 'Remote', 'Contract',
 'Design beautiful and intuitive user experiences for our SaaS platform. Minimum 3 years of product design experience required.',
 '$80 - $120/hr',
 '["Figma", "UI/UX", "User Research", "Prototyping"]'::jsonb),

('DevOps Engineer', 'CloudScale Systems', 'Austin, TX • Remote', 'Full-time',
 'Build and maintain our infrastructure at scale. Help us transition to a fully cloud-native architecture.',
 '$110k - $150k',
 '["Docker", "Kubernetes", "CI/CD", "Terraform"]'::jsonb),

('Frontend Developer', 'StartupX', 'Remote', 'Full-time',
 'Create engaging user interfaces for our fintech platform. Work with modern React ecosystem and help shape our frontend architecture.',
 '$90k - $130k',
 '["React", "TypeScript", "Next.js", "GraphQL"]'::jsonb),

('Data Engineer', 'DataFlow Analytics', 'London, UK', 'Full-time',
 'Design and implement scalable data pipelines. Work with terabytes of data and help our analysts derive valuable insights.',
 '£60k - £85k',
 '["Python", "Spark", "Airflow", "BigQuery"]'::jsonb),

('Security Engineer', 'SecureFort', 'Seattle, WA', 'Full-time',
 'Protect our infrastructure and applications from threats. Conduct security audits and implement best practices.',
 '$130k - $180k',
 '["Security", "Penetration Testing", "AWS", "Kubernetes"]'::jsonb),

('UX Researcher', 'UserInsights', 'Berlin, Germany', 'Full-time',
 'Conduct user research and usability studies to inform product decisions. Work closely with design and product teams.',
 '€65k - €85k',
 '["User Research", "Prototyping", "Data Analysis", "Figma"]'::jsonb),

('Backend Developer', 'CloudSync', 'Toronto, Canada', 'Full-time',
 'Build robust, scalable APIs and microservices. Work with distributed systems and modern backend technologies.',
 'C$95k - $130k',
 '["Go", "Python", "PostgreSQL", "Microservices"]'::jsonb),

('Content Marketing Manager', 'BrandVox', 'Chicago, IL', 'Full-time',
 'Create compelling content and manage our marketing strategy. Grow our brand presence across digital channels.',
 '$70k - $95k',
 '["Content Writing", "SEO", "Social Media", "Analytics"]'::jsonb)
ON CONFLICT DO NOTHING;
