"""
Management script to load sample job data
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'utopiahire.settings')
django.setup()

from jobs.models import Job

# Sample jobs data
sample_jobs = [
    {
        'title': 'Senior Full Stack Developer',
        'company': 'TechVenture Inc.',
        'location': 'San Francisco, CA • Remote',
        'type': 'fulltime',
        'description': 'Join our innovative team to build next-generation web applications. We are looking for a senior developer with 5+ years of experience in modern JavaScript frameworks.',
        'salary': '$120k - $160k',
        'skills': ['JavaScript', 'React', 'Node.js', 'AWS']
    },
    {
        'title': 'Machine Learning Engineer',
        'company': 'AI Solutions Corp',
        'location': 'New York, NY',
        'type': 'fulltime',
        'description': 'Develop cutting-edge ML models for our product recommendation system. Work with a world-class team of data scientists and engineers.',
        'salary': '$150k - $200k',
        'skills': ['Python', 'TensorFlow', 'PyTorch', 'MLOps']
    },
    {
        'title': 'Product Designer',
        'company': 'CreativeStudio',
        'location': 'Remote',
        'type': 'contract',
        'description': 'Design beautiful and intuitive user experiences for our SaaS platform. Minimum 3 years of product design experience required.',
        'salary': '$80 - $120/hr',
        'skills': ['Figma', 'UI/UX', 'User Research', 'Prototyping']
    },
    {
        'title': 'DevOps Engineer',
        'company': 'CloudScale Systems',
        'location': 'Austin, TX • Remote',
        'type': 'fulltime',
        'description': 'Build and maintain our infrastructure at scale. Help us transition to a fully cloud-native architecture.',
        'salary': '$110k - $150k',
        'skills': ['Docker', 'Kubernetes', 'CI/CD', 'Terraform']
    },
    {
        'title': 'Frontend Developer',
        'company': 'StartupX',
        'location': 'Remote',
        'type': 'fulltime',
        'description': 'Create engaging user interfaces for our fintech platform. Work with modern React ecosystem and help shape our frontend architecture.',
        'salary': '$90k - $130k',
        'skills': ['React', 'TypeScript', 'Next.js', 'GraphQL']
    },
    {
        'title': 'Data Engineer',
        'company': 'DataFlow Analytics',
        'location': 'London, UK',
        'type': 'fulltime',
        'description': 'Design and implement scalable data pipelines. Work with terabytes of data and help our analysts derive valuable insights.',
        'salary': '£60k - £85k',
        'skills': ['Python', 'Spark', 'Airflow', 'BigQuery']
    },
    {
        'title': 'Security Engineer',
        'company': 'SecureFort',
        'location': 'Seattle, WA',
        'type': 'fulltime',
        'description': 'Protect our infrastructure and applications from threats. Conduct security audits and implement best practices.',
        'salary': '$130k - $180k',
        'skills': ['Security', 'Penetration Testing', 'AWS', 'Kubernetes']
    },
    {
        'title': 'UX Researcher',
        'company': 'UserInsights',
        'location': 'Berlin, Germany',
        'type': 'fulltime',
        'description': 'Conduct user research and usability studies to inform product decisions. Work closely with design and product teams.',
        'salary': '€65k - €85k',
        'skills': ['User Research', 'Prototyping', 'Data Analysis', 'Figma']
    },
    {
        'title': 'Backend Developer',
        'company': 'CloudSync',
        'location': 'Toronto, Canada',
        'type': 'fulltime',
        'description': 'Build robust, scalable APIs and microservices. Work with distributed systems and modern backend technologies.',
        'salary': 'C$95k - $130k',
        'skills': ['Go', 'Python', 'PostgreSQL', 'Microservices']
    },
    {
        'title': 'Content Marketing Manager',
        'company': 'BrandVox',
        'location': 'Chicago, IL',
        'type': 'fulltime',
        'description': 'Create compelling content and manage our marketing strategy. Grow our brand presence across digital channels.',
        'salary': '$70k - $95k',
        'skills': ['Content Writing', 'SEO', 'Social Media', 'Analytics']
    },
]

def load_sample_data():
    """Load sample jobs into database"""
    created_count = 0
    for job_data in sample_jobs:
        job, created = Job.objects.get_or_create(
            title=job_data['title'],
            company=job_data['company'],
            defaults=job_data
        )
        if created:
            created_count += 1
            print(f"Created: {job.title} at {job.company}")
    
    print(f"\nTotal jobs created: {created_count}")
    print(f"Total jobs in database: {Job.objects.count()}")

if __name__ == '__main__':
    load_sample_data()

