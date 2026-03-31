# # newwww
# import streamlit as st

# # set_page_config MUST be the FIRST Streamlit command
# st.set_page_config(
#     page_title="College Resume Builder",
#     page_icon="🎓",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Now import other modules
# import os
# import subprocess
# import uuid
# from datetime import datetime
# from pathlib import Path
# import tempfile
# import shutil

# # Load environment variables
# from dotenv import load_dotenv
# load_dotenv()

# # Debug: Check if API key is loaded
# api_key = os.getenv("GEMINI_API_KEY")
# print(f"\n🔑 DEBUG: API Key loaded: {'✅ YES' if api_key else '❌ NO'}")
# if api_key:
#     print(f"📋 API Key starts with: {api_key[:10]}...")
#     print(f"📏 API Key length: {len(api_key)} characters")

# # Now import your utilities
# from utils.ai_enhancer import get_enhancer, enhance_text_with_ai, is_ai_available
# from utils.latex_generator import fill_latex_template, get_available_templates

# # Custom CSS - This comes AFTER set_page_config
# st.markdown("""
# <style>
#     .main-header {
#         font-size: 2.5rem;
#         color: #1E3A8A;
#         text-align: center;
#         margin-bottom: 1rem;
#     }
#     .sub-header {
#         color: #4B5563;
#         text-align: center;
#         margin-bottom: 2rem;
#     }
#     .stButton button {
#         width: 100%;
#         border-radius: 8px;
#         font-weight: bold;
#     }
#     .stDownloadButton button {
#         background-color: #10B981 !important;
#         color: white !important;
#     }
#     .section-box {
#         padding: 1.5rem;
#         border-radius: 10px;
#         border: 1px solid #E5E7EB;
#         margin-bottom: 1rem;
#         background-color: #F9FAFB;
#     }
#     .ai-badge {
#         background-color: #DBEAFE;
#         color: #1E40AF;
#         padding: 0.2rem 0.5rem;
#         border-radius: 4px;
#         font-size: 0.8rem;
#         font-weight: bold;
#     }
#     .ai-improvement {
#         background-color: #F0F9FF;
#         border-left: 4px solid #3B82F6;
#         padding: 10px;
#         margin: 10px 0;
#         border-radius: 4px;
#     }
# </style>
# """, unsafe_allow_html=True)

# def manual_text_improvement(text):
#     """Manually improve text when AI fails - MORE AGGRESSIVE VERSION"""
#     if not text or not text.strip():
#         return text
    
#     # Common fixes dictionary
#     fixes = {
#         'btech': 'BTech',
#         'cse': 'CSE', 
#         'cs': 'Computer Science',
#         'ai': 'AI',
#         'ml': 'Machine Learning',
#         'gpa': 'GPA',
#         'html': 'HTML',
#         'css': 'CSS',
#         'js': 'JavaScript',
#         'javascript': 'JavaScript',
#         'sql': 'SQL',
#         'nosql': 'NoSQL',
#         'mongodb': 'MongoDB',
#         'express': 'Express.js',
#         'nodejs': 'Node.js',
#         'node': 'Node.js',
#         'react': 'React',
#         'python': 'Python',
#         'java': 'Java',
#         'c++': 'C++',
#         'c': 'C',
#         'github': 'GitHub',
#         'linkedin': 'LinkedIn',
#         'vscode': 'VS Code',
#         'vs code': 'VS Code',
#         'pycharm': 'PyCharm',
#         'english': 'English',
#         'hindi': 'Hindi',
#         'punjabi': 'Punjabi',
#         'tdp': 'TDP',
#         'optum': 'Optum',
#         'srt': 'SRT',
#         'gurugram': 'Gurugram',
#         'bhubaneshwar': 'Bhubaneshwar',
#         'odisha': 'Odisha',
#         'kit': 'KIIT',
#         'kiit': 'KIIT',
#         'streamlit': 'Streamlit',
#         'langchain': 'LangChain',
#         'chromadb': 'ChromaDB',
#         'pypdf2': 'PyPDF2',
#         'beautifulsoup': 'BeautifulSoup',
#         'gemini': 'Gemini',
#         'jframe': 'JFrame',
#         'mysql': 'MySQL',
#         'canva': 'Canva',
#     }
    
#     lines = text.split('\n')
#     improved_lines = []
    
#     for line in lines:
#         line = line.strip()
#         if not line:
#             continue
        
#         # Convert to bullet points if starts with dash
#         if line.startswith('-') and not line.startswith('--'):
#             line = '• ' + line[1:].strip()
        
#         # Fix personal pronouns
#         line = line.replace(' i ', ' I ')
#         line = line.replace(" i'm ", " I'm ")
#         line = line.replace(" i've ", " I've ")
#         line = line.replace(" i'll ", " I'll ")
        
#         # Apply fixes
#         for wrong, right in fixes.items():
#             # Whole word replacement (case insensitive)
#             import re
#             pattern = r'\b' + re.escape(wrong) + r'\b'
#             line = re.sub(pattern, right, line, flags=re.IGNORECASE)
        
#         # Capitalize first letter
#         if line and line[0].islower():
#             line = line[0].upper() + line[1:]
        
#         # Capitalize after bullet
#         if line.startswith('•') and len(line) > 2 and line[2].islower():
#             line = line[:2] + line[2].upper() + line[3:]
        
#         improved_lines.append(line)
    
#     result = '\n'.join(improved_lines)
    
#     # Special handling for comma-separated lists (skills)
#     if ',' in result and len(result.split('\n')) == 1:
#         # It's likely a comma-separated list like skills
#         items = [item.strip() for item in result.split(',')]
#         items = [item[0].upper() + item[1:] if item and item[0].islower() else item for item in items]
#         result = ', '.join(items)
    
#     return result

# def apply_ai_enhancement(resume_data):
#     """
#     Apply AI enhancement to ALL resume sections automatically
#     """
#     if not st.session_state.get('ai_enabled', True):
#         return resume_data
    
#     enhancer = get_enhancer()
#     if not enhancer or not enhancer.is_available():
#         return resume_data
    
#     # Store original for comparison
#     original_data = {
#         'summary': resume_data['personal']['objective'],
#         'experience': [exp['description'] for exp in resume_data['experience'] if exp.get('description')],
#         'projects': [proj['description'] for proj in resume_data['projects'] if proj.get('description')]
#     }
    
#     # 1. Enhance summary/objective
#     if resume_data['personal']['objective'] and resume_data['personal']['objective'].strip():
#         enhanced_summary = enhancer.enhance_text(
#             resume_data['personal']['objective'],
#             context="Professional resume summary for college student",
#             enhancement_type="summary"
#         )
#         if enhanced_summary and enhanced_summary != resume_data['personal']['objective']:
#             resume_data['personal']['objective'] = enhanced_summary
    
#     # 2. Enhance education achievements
#     for edu in resume_data['education']:
#         if edu.get('achievements') and edu['achievements'].strip():
#             enhanced = enhancer.enhance_text(
#                 edu['achievements'],
#                 context="Academic achievements and honors",
#                 enhancement_type="bullet"
#             )
#             if enhanced and enhanced != edu['achievements']:
#                 edu['achievements'] = enhanced
    
#     # 3. Enhance experience descriptions
#     for exp in resume_data['experience']:
#         if exp.get('description') and exp['description'].strip():
#             enhanced = enhancer.enhance_text(
#                 exp['description'],
#                 context=f"{exp.get('position', 'Position')} at {exp.get('company', 'Company')}",
#                 enhancement_type="bullet"
#             )
#             if enhanced and enhanced != exp['description']:
#                 exp['description'] = enhanced
    
#     # 4. Enhance project descriptions
#     for proj in resume_data['projects']:
#         if proj.get('description') and proj['description'].strip():
#             enhanced = enhancer.enhance_text(
#                 proj['description'],
#                 context=f"Technical project: {proj.get('name', 'Project')}",
#                 enhancement_type="bullet"
#             )
#             if enhanced and enhanced != proj['description']:
#                 proj['description'] = enhanced
    
#     # 5. Enhance skills formatting
#     for skill_type in ['programming', 'frameworks', 'tools', 'languages', 'certifications']:
#         if resume_data['skills'].get(skill_type) and resume_data['skills'][skill_type].strip():
#             enhanced = enhancer.enhance_text(
#                 resume_data['skills'][skill_type],
#                 context=f"{skill_type.replace('_', ' ').title()} skills",
#                 enhancement_type="skill"
#             )
#             if enhanced and enhanced != resume_data['skills'][skill_type]:
#                 resume_data['skills'][skill_type] = enhanced
    
#     # 6. Apply MANUAL improvements to ALL text (as fallback and for AI failures)
#     print("\n🛠️ Applying manual improvements to all fields...")
    
#     # Personal info
#     resume_data['personal']['objective'] = manual_text_improvement(resume_data['personal']['objective'])
#     print("  ✓ Summary improved")
    
#     # Education
#     for edu in resume_data['education']:
#         for key in ['institution', 'degree', 'location', 'achievements']:
#             if key in edu and edu[key]:
#                 edu[key] = manual_text_improvement(edu[key])
#     print("  ✓ Education improved")
    
#     # Experience
#     for exp in resume_data['experience']:
#         for key in ['company', 'position', 'location', 'description']:
#             if key in exp and exp[key]:
#                 exp[key] = manual_text_improvement(exp[key])
#     print("  ✓ Experience improved")
    
#     # Projects
#     for proj in resume_data['projects']:
#         for key in ['name', 'description', 'technologies']:
#             if key in proj and proj[key]:
#                 proj[key] = manual_text_improvement(proj[key])
#     print("  ✓ Projects improved")
    
#     # Skills
#     for skill_type in resume_data['skills']:
#         if resume_data['skills'][skill_type]:
#             resume_data['skills'][skill_type] = manual_text_improvement(resume_data['skills'][skill_type])
#     print("  ✓ Skills improved")
    
#     # Check if any changes were made by AI
#     changes_made = (
#         original_data['summary'] != resume_data['personal']['objective'] or
#         any(orig != exp['description'] for orig, exp in zip(original_data['experience'], resume_data['experience']) if exp.get('description')) or
#         any(orig != proj['description'] for orig, proj in zip(original_data['projects'], resume_data['projects']) if proj.get('description'))
#     )
    
#     resume_data['_ai_enhanced'] = changes_made
    
#     return resume_data

# # Initialize session state
# def init_session_state():
#     if 'resume_id' not in st.session_state:
#         st.session_state.resume_id = str(uuid.uuid4())[:8]
    
#     # Personal Info
#     if 'personal_info' not in st.session_state:
#         st.session_state.personal_info = {
#             'name': '',
#             'email': '',
#             'phone': '',
#             'linkedin': '',
#             'github': '',
#             'portfolio': '',
#             'objective': ''
#         }
    
#     # Education
#     if 'education' not in st.session_state:
#         st.session_state.education = [{
#             'institution': '',
#             'degree': '',
#             'gpa': '',
#             'years': '',
#             'location': '',
#             'achievements': ''
#         }]
    
#     # Experience
#     if 'experience' not in st.session_state:
#         st.session_state.experience = [{
#             'company': '',
#             'position': '',
#             'years': '',
#             'location': '',
#             'description': ''
#         }]
    
#     # Projects
#     if 'projects' not in st.session_state:
#         st.session_state.projects = [{
#             'name': '',
#             'description': '',
#             'technologies': '',
#             'link': ''
#         }]
    
#     # Skills
#     if 'skills' not in st.session_state:
#         st.session_state.skills = {
#             'programming': '',
#             'frameworks': '',
#             'tools': '',
#             'languages': '',
#             'certifications': ''
#         }
    
#     # Template settings
#     if 'template_settings' not in st.session_state:
#         st.session_state.template_settings = {
#             'template': 'simple',
#             'color': 'blue',
#             'font': 'Arial'
#         }
    
#     # AI settings
#     if 'ai_enabled' not in st.session_state:
#         st.session_state.ai_enabled = True
    
#     if 'ai_strength' not in st.session_state:
#         st.session_state.ai_strength = 2

# init_session_state()

# # Test AI connection
# print("\n" + "="*50)
# print("🧪 FINAL AI TEST")
# print("="*50)

# enhancer = get_enhancer()
# print(f"Enhancer: {enhancer}")
# print(f"AI Available: {enhancer.is_available() if enhancer else False}")

# if enhancer and enhancer.is_available():
#     # Test with a simple example
#     test_text = "i am final year btech cse student"
#     print(f"\nTesting enhancement...")
#     print(f"Input: '{test_text}'")
    
#     result = enhancer.enhance_text(test_text, "test", "summary")
#     print(f"Output: '{result}'")
    
#     if test_text != result:
#         print("✅ AI IS WORKING! Text was enhanced.")
#     else:
#         print("⚠️ AI returned same text (might be rate limited)")
# else:
#     print("❌ AI not available - check API key and model")

# print("="*50)

# # Title and Header
# st.markdown('<h1 class="main-header">🎓 College Resume Builder</h1>', unsafe_allow_html=True)
# st.markdown('<p class="sub-header">Create professional LaTeX resumes in minutes • AI-powered enhancements</p>', unsafe_allow_html=True)

# # Sidebar
# with st.sidebar:
#     st.image("https://img.icons8.com/color/96/000000/resume.png", width=80)
#     st.markdown("### Resume Settings")
    
#     # Template selection
#     templates = get_available_templates()
#     if not templates:
#         st.error("No templates found. Please create templates directory.")
#     else:
#         selected_template = st.selectbox(
#             "📄 Template Style",
#             list(templates.keys()),
#             format_func=lambda x: templates[x]['name'],
#             index=0
#         )
#         st.session_state.template_settings['template'] = selected_template
    
#     # Color scheme
#     colors = {
#         'blue': 'Professional Blue',
#         'navy': 'Deep Navy',
#         'green': 'Forest Green',
#         'purple': 'Royal Purple',
#         'red': 'Crimson Red',
#         'black': 'Classic Black'
#     }
#     selected_color = st.selectbox(
#         "🎨 Color Theme",
#         list(colors.keys()),
#         format_func=lambda x: colors[x],
#         index=0
#     )
#     st.session_state.template_settings['color'] = selected_color
    
#     # Font selection
#     fonts = ['Arial', 'Times New Roman', 'Helvetica', 'Palatino', 'Computer Modern']
#     selected_font = st.selectbox("🔤 Font Family", fonts, index=0)
#     st.session_state.template_settings['font'] = selected_font
    
#     st.divider()
    
#     # AI Settings
#     st.markdown("### 🤖 AI Assistant")
    
#     ai_available = is_ai_available()
#     if ai_available:
#         ai_enabled = st.toggle("Enable AI Features", value=True, help="AI will automatically enhance all text when generating PDF")
#         st.session_state.ai_enabled = ai_enabled
        
#         if ai_enabled:
#             st.success("✅ AI will enhance your resume automatically")
            
#             ai_strength = st.select_slider(
#                 "AI Enhancement Level",
#                 options=[1, 2, 3],
#                 value=2,
#                 format_func=lambda x: {1: "Light", 2: "Medium", 3: "Strong"}[x]
#             )
#             st.session_state.ai_strength = ai_strength
            
#             st.caption("💡 AI will automatically:")
#             st.caption("• Improve grammar & wording")
#             st.caption("• Format bullet points professionally")
#             st.caption("• Capitalize all text properly")
#             st.caption("• Suggest better phrasing")
#     else:
#         st.warning("⚠️ AI Assistant Offline")
#         st.info("Set GEMINI_API_KEY in .env file to enable AI features")
#         st.session_state.ai_enabled = False
    
#     st.divider()
    
#     # Quick Actions
#     st.markdown("### ⚡ Quick Actions")
    
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("🔄 Reset Form", use_container_width=True):
#             for key in list(st.session_state.keys()):
#                 if key != 'resume_id':
#                     del st.session_state[key]
#             init_session_state()
#             st.rerun()
    
#     with col2:
#         if st.button("📋 Example Data", use_container_width=True):
#             # Fill with example data
#             st.session_state.personal_info = {
#                 'name': 'John Doe',
#                 'email': 'john.doe@college.edu',
#                 'phone': '+1 (123) 456-7890',
#                 'linkedin': 'linkedin.com/in/johndoe',
#                 'github': 'github.com/johndoe',
#                 'portfolio': 'johndoe.dev',
#                 'objective': 'Computer Science student with expertise in full-stack development and machine learning. Seeking internship opportunities to apply technical skills in real-world projects.'
#             }
#             st.session_state.education = [{
#                 'institution': 'University of Technology',
#                 'degree': 'B.Tech in Computer Science',
#                 'gpa': '3.8/4.0',
#                 'years': '2021 - 2025',
#                 'location': 'City, State',
#                 'achievements': 'Dean\'s List, Academic Scholarship'
#             }]
#             st.session_state.experience = [{
#                 'company': 'Tech Company Inc.',
#                 'position': 'Software Developer Intern',
#                 'years': 'Jun 2023 - Aug 2023',
#                 'location': 'Remote',
#                 'description': '• Developed web applications using React and Node.js\n• Implemented REST APIs and database schemas\n• Collaborated with team using Git and Agile methodology'
#             }]
#             st.session_state.projects = [{
#                 'name': 'E-commerce Website',
#                 'description': '• Built full-stack e-commerce platform with user authentication\n• Integrated payment gateway and inventory management\n• Deployed on AWS with CI/CD pipeline',
#                 'technologies': 'React, Node.js, MongoDB, AWS',
#                 'link': 'github.com/johndoe/ecommerce'
#             }]
#             st.session_state.skills = {
#                 'programming': 'Python, Java, JavaScript, C++, SQL',
#                 'frameworks': 'React, Node.js, TensorFlow, Django, Spring Boot',
#                 'tools': 'Git, Docker, AWS, VS Code, JIRA',
#                 'languages': 'English (Fluent), Spanish (Intermediate)',
#                 'certifications': 'AWS Certified Developer, Google Data Analytics'
#             }
            
#             # Enhance example data with AI if available
#             if st.session_state.ai_enabled:
#                 enhancer = get_enhancer()
#                 if enhancer and enhancer.is_available():
#                     with st.spinner("Enhancing example data with AI..."):
#                         # Enhance objective
#                         enhanced_obj = enhancer.enhance_text(
#                             st.session_state.personal_info['objective'],
#                             context="Software engineering internship",
#                             enhancement_type="summary"
#                         )
#                         if enhanced_obj and enhanced_obj != st.session_state.personal_info['objective']:
#                             st.session_state.personal_info['objective'] = enhanced_obj
                        
#                         # Enhance experience
#                         enhanced_exp = enhancer.enhance_text(
#                             st.session_state.experience[0]['description'],
#                             context="Software Developer Intern",
#                             enhancement_type="bullet"
#                         )
#                         if enhanced_exp and enhanced_exp != st.session_state.experience[0]['description']:
#                             st.session_state.experience[0]['description'] = enhanced_exp
            
#             st.rerun()

# # Main Content - Tabs
# tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
#     "👤 Personal", "🎓 Education", "💼 Experience", 
#     "🚀 Projects", "🛠️ Skills", "📄 Generate"
# ])

# # Tab 1: Personal Information
# with tab1:
#     st.markdown("### 👤 Personal Information")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.session_state.personal_info['name'] = st.text_input(
#             "Full Name *",
#             value=st.session_state.personal_info['name'],
#             placeholder="John Doe"
#         )
        
#         st.session_state.personal_info['email'] = st.text_input(
#             "Email *",
#             value=st.session_state.personal_info['email'],
#             placeholder="john.doe@college.edu"
#         )
        
#         st.session_state.personal_info['phone'] = st.text_input(
#             "Phone",
#             value=st.session_state.personal_info['phone'],
#             placeholder="+1 (123) 456-7890"
#         )
    
#     with col2:
#         st.session_state.personal_info['linkedin'] = st.text_input(
#             "LinkedIn URL",
#             value=st.session_state.personal_info['linkedin'],
#             placeholder="linkedin.com/in/username"
#         )
        
#         st.session_state.personal_info['github'] = st.text_input(
#             "GitHub URL",
#             value=st.session_state.personal_info['github'],
#             placeholder="github.com/username"
#         )
        
#         st.session_state.personal_info['portfolio'] = st.text_input(
#             "Portfolio Website",
#             value=st.session_state.personal_info['portfolio'],
#             placeholder="yourportfolio.dev"
#         )
    
#     # Professional Summary with AI Enhancement
#     st.markdown("### 📝 Professional Summary")
    
#     summary_col1, summary_col2 = st.columns([4, 1])
#     with summary_col1:
#         objective = st.text_area(
#             "Write a brief professional summary (2-3 sentences)",
#             value=st.session_state.personal_info['objective'],
#             height=120,
#             placeholder="Describe your career goals, key skills, and what you're seeking..."
#         )
#     with summary_col2:
#         if st.session_state.ai_enabled and objective.strip():
#             if st.button("✨ Enhance", key="enhance_summary", use_container_width=True):
#                 with st.spinner("AI is enhancing..."):
#                     enhanced = enhance_text_with_ai(
#                         objective,
#                         context="Resume summary for college student",
#                         enhancement_type="summary"
#                     )
#                     if enhanced and enhanced != objective:
#                         st.session_state.personal_info['objective'] = enhanced
#                         st.success("Summary enhanced!")
#                         st.rerun()
#                     else:
#                         st.warning("No changes made by AI")
    
#     st.session_state.personal_info['objective'] = objective

# # Tab 2: Education
# with tab2:
#     st.markdown("### 🎓 Education")
    
#     for i, edu in enumerate(st.session_state.education):
#         with st.expander(f"Education {i+1}", expanded=i==0):
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 st.session_state.education[i]['institution'] = st.text_input(
#                     f"Institution {i+1} *",
#                     value=edu['institution'],
#                     key=f"inst_{i}",
#                     placeholder="University Name"
#                 )
                
#                 st.session_state.education[i]['degree'] = st.text_input(
#                     f"Degree {i+1} *",
#                     value=edu['degree'],
#                     key=f"degree_{i}",
#                     placeholder="B.Tech in Computer Science"
#                 )
                
#                 st.session_state.education[i]['gpa'] = st.text_input(
#                     f"GPA {i+1}",
#                     value=edu['gpa'],
#                     key=f"gpa_{i}",
#                     placeholder="3.8/4.0"
#                 )
            
#             with col2:
#                 st.session_state.education[i]['years'] = st.text_input(
#                     f"Years {i+1} *",
#                     value=edu['years'],
#                     key=f"years_{i}",
#                     placeholder="2021 - 2025"
#                 )
                
#                 st.session_state.education[i]['location'] = st.text_input(
#                     f"Location {i+1}",
#                     value=edu['location'],
#                     key=f"location_{i}",
#                     placeholder="City, State"
#                 )
            
#             # Achievements with AI help
#             achievement_col1, achievement_col2 = st.columns([4, 1])
#             with achievement_col1:
#                 achievements = st.text_area(
#                     f"Achievements & Awards {i+1}",
#                     value=edu['achievements'],
#                     key=f"achievements_{i}",
#                     height=80,
#                     placeholder="Dean's List, Scholarships, Honors, etc."
#                 )
#             with achievement_col2:
#                 if st.session_state.ai_enabled and achievements.strip():
#                     if st.button("✨ Enhance", key=f"enhance_achievements_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             enhanced = enhance_text_with_ai(
#                                 achievements,
#                                 context="Academic achievements for resume",
#                                 enhancement_type="bullet"
#                             )
#                             if enhanced and enhanced != achievements:
#                                 st.session_state.education[i]['achievements'] = enhanced
#                                 st.success("Achievements enhanced!")
#                                 st.rerun()
#                             else:
#                                 st.warning("No changes made by AI")
            
#             st.session_state.education[i]['achievements'] = achievements
    
#     # Add/Remove Education buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Another Education", use_container_width=True):
#             st.session_state.education.append({
#                 'institution': '',
#                 'degree': '',
#                 'gpa': '',
#                 'years': '',
#                 'location': '',
#                 'achievements': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.education) > 1:
#             if st.button("➖ Remove Last Education", use_container_width=True):
#                 st.session_state.education.pop()
#                 st.rerun()

# # Tab 3: Experience
# with tab3:
#     st.markdown("### 💼 Work Experience")
    
#     for i, exp in enumerate(st.session_state.experience):
#         with st.expander(f"Experience {i+1}", expanded=i==0):
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 st.session_state.experience[i]['company'] = st.text_input(
#                     f"Company {i+1} *",
#                     value=exp['company'],
#                     key=f"company_{i}",
#                     placeholder="Company Name"
#                 )
                
#                 st.session_state.experience[i]['position'] = st.text_input(
#                     f"Position {i+1} *",
#                     value=exp['position'],
#                     key=f"position_{i}",
#                     placeholder="Software Developer Intern"
#                 )
            
#             with col2:
#                 st.session_state.experience[i]['years'] = st.text_input(
#                     f"Duration {i+1} *",
#                     value=exp['years'],
#                     key=f"exp_years_{i}",
#                     placeholder="Jun 2023 - Aug 2023"
#                 )
                
#                 st.session_state.experience[i]['location'] = st.text_input(
#                     f"Location {i+1}",
#                     value=exp['location'],
#                     key=f"exp_location_{i}",
#                     placeholder="Remote / City, State"
#                 )
            
#             # Description with AI enhancement
#             desc_col1, desc_col2 = st.columns([4, 1])
#             with desc_col1:
#                 description = st.text_area(
#                     f"Responsibilities & Achievements {i+1} *",
#                     value=exp['description'],
#                     key=f"description_{i}",
#                     height=100,
#                     placeholder="• Developed features using Python and React\n• Optimized database queries improving performance by 30%\n• Collaborated with team using Agile methodology"
#                 )
#             with desc_col2:
#                 if st.session_state.ai_enabled and description.strip():
#                     if st.button("✨ Enhance", key=f"enhance_exp_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             enhanced = enhance_text_with_ai(
#                                 description,
#                                 context=f"{exp['position']} at {exp['company']}",
#                                 enhancement_type="bullet"
#                             )
#                             if enhanced and enhanced != description:
#                                 st.session_state.experience[i]['description'] = enhanced
#                                 st.success("Experience enhanced!")
#                                 st.rerun()
#                             else:
#                                 st.warning("No changes made by AI")
            
#             st.session_state.experience[i]['description'] = description
    
#     # Add/Remove Experience buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Another Experience", use_container_width=True):
#             st.session_state.experience.append({
#                 'company': '',
#                 'position': '',
#                 'years': '',
#                 'location': '',
#                 'description': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.experience) > 1:
#             if st.button("➖ Remove Last Experience", use_container_width=True):
#                 st.session_state.experience.pop()
#                 st.rerun()

# # Tab 4: Projects
# with tab4:
#     st.markdown("### 🚀 Projects")
    
#     for i, proj in enumerate(st.session_state.projects):
#         with st.expander(f"Project {i+1}", expanded=i==0):
#             st.session_state.projects[i]['name'] = st.text_input(
#                 f"Project Name {i+1} *",
#                 value=proj['name'],
#                 key=f"proj_name_{i}",
#                 placeholder="E-commerce Website"
#             )
            
#             # Description with AI enhancement
#             desc_col1, desc_col2 = st.columns([4, 1])
#             with desc_col1:
#                 description = st.text_area(
#                     f"Project Description {i+1} *",
#                     value=proj['description'],
#                     key=f"proj_desc_{i}",
#                     height=100,
#                     placeholder="• Built full-stack e-commerce platform with React and Node.js\n• Implemented user authentication and payment gateway\n• Deployed on AWS with CI/CD pipeline"
#                 )
#             with desc_col2:
#                 if st.session_state.ai_enabled and description.strip():
#                     if st.button("✨ Enhance", key=f"enhance_proj_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             enhanced = enhance_text_with_ai(
#                                 description,
#                                 context=f"Project: {proj['name']}",
#                                 enhancement_type="bullet"
#                             )
#                             if enhanced and enhanced != description:
#                                 st.session_state.projects[i]['description'] = enhanced
#                                 st.success("Project description enhanced!")
#                                 st.rerun()
#                             else:
#                                 st.warning("No changes made by AI")
            
#             st.session_state.projects[i]['description'] = description
            
#             col1, col2 = st.columns(2)
#             with col1:
#                 st.session_state.projects[i]['technologies'] = st.text_input(
#                     f"Technologies Used {i+1}",
#                     value=proj['technologies'],
#                     key=f"proj_tech_{i}",
#                     placeholder="React, Node.js, MongoDB, AWS"
#                 )
#             with col2:
#                 st.session_state.projects[i]['link'] = st.text_input(
#                     f"Project Link {i+1}",
#                     value=proj['link'],
#                     key=f"proj_link_{i}",
#                     placeholder="github.com/username/project"
#                 )
    
#     # Add/Remove Project buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Another Project", use_container_width=True):
#             st.session_state.projects.append({
#                 'name': '',
#                 'description': '',
#                 'technologies': '',
#                 'link': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.projects) > 1:
#             if st.button("➖ Remove Last Project", use_container_width=True):
#                 st.session_state.projects.pop()
#                 st.rerun()

# # Tab 5: Skills
# with tab5:
#     st.markdown("### 🛠️ Skills & Certifications")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.markdown("#### 💻 Technical Skills")
        
#         programming = st.text_area(
#             "Programming Languages",
#             value=st.session_state.skills['programming'],
#             height=80,
#             placeholder="Python, Java, JavaScript, C++, SQL"
#         )
#         st.session_state.skills['programming'] = programming
        
#         frameworks = st.text_area(
#             "Frameworks & Libraries",
#             value=st.session_state.skills['frameworks'],
#             height=80,
#             placeholder="React, Node.js, TensorFlow, Django, Spring Boot"
#         )
#         st.session_state.skills['frameworks'] = frameworks
        
#         tools = st.text_area(
#             "Tools & Platforms",
#             value=st.session_state.skills['tools'],
#             height=80,
#             placeholder="Git, Docker, AWS, VS Code, JIRA"
#         )
#         st.session_state.skills['tools'] = tools
    
#     with col2:
#         st.markdown("#### 📚 Other Skills")
        
#         languages = st.text_area(
#             "Languages",
#             value=st.session_state.skills['languages'],
#             height=80,
#             placeholder="English (Fluent), Spanish (Intermediate), Hindi (Native)"
#         )
#         st.session_state.skills['languages'] = languages
        
#         certifications = st.text_area(
#             "Certifications",
#             value=st.session_state.skills['certifications'],
#             height=80,
#             placeholder="AWS Certified Developer, Google Data Analytics, Scrum Master"
#         )
#         st.session_state.skills['certifications'] = certifications
        
#         # AI skill suggestion
#         if st.session_state.ai_enabled:
#             if st.button("💡 Suggest Skills", use_container_width=True):
#                 education = st.session_state.education[0]['degree'] if st.session_state.education else "Computer Science"
#                 with st.spinner("AI is suggesting skills..."):
#                     enhancer = get_enhancer()
#                     if enhancer and enhancer.is_available():
#                         prompt = f"""Suggest 8-10 relevant skills for a {education} student.
#                         Include technical, tools, and soft skills.
#                         Format as comma-separated list."""
                        
#                         try:
#                             response = enhancer.model.generate_content(prompt)
#                             suggested = response.text.strip()
#                             if suggested:
#                                 st.markdown("#### 🤖 Suggested Skills:")
#                                 st.info(suggested)
                                
#                                 # Option to apply suggestions
#                                 if st.button("Apply to Programming Skills", key="apply_skills"):
#                                     st.session_state.skills['programming'] = suggested
#                                     st.success("Skills applied!")
#                                     st.rerun()
#                         except Exception as e:
#                             st.warning(f"Could not fetch suggestions: {e}")

# # Tab 6: Generate Resume
# with tab6:
#     st.markdown("### 📄 Generate & Download Resume")
    
#     # Validation
#     required_fields = [
#         (st.session_state.personal_info['name'], "Full Name"),
#         (st.session_state.personal_info['email'], "Email"),
#     ]
    
#     # Only require education if there's at least one entry with institution
#     if st.session_state.education and st.session_state.education[0]['institution']:
#         required_fields.append((st.session_state.education[0]['institution'], "Institution"))
    
#     missing_fields = [field for value, field in required_fields if not value.strip()]
    
#     if missing_fields:
#         st.error(f"⚠️ Please fill required fields: {', '.join(missing_fields)}")
    
#     # Show AI status
#     if st.session_state.ai_enabled:
#         ai_status = "✅ AI Enhancement: **ENABLED**"
#         ai_help = "Your resume will be automatically enhanced with AI before generation."
#     else:
#         ai_status = "⚠️ AI Enhancement: **DISABLED**"
#         ai_help = "Enable AI in sidebar for automatic improvements."
    
#     st.markdown(f"""
#     <div class="ai-improvement">
#     <strong>{ai_status}</strong><br>
#     <small>{ai_help}</small>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Generate button
#     if st.button("🚀 Generate Resume PDF", type="primary", use_container_width=True, disabled=bool(missing_fields)):
#         with st.spinner("Generating your professional resume..."):
#             try:
#                 # Prepare data - ensure all fields exist
#                 resume_data = {
#                     'personal': {
#                         'name': st.session_state.personal_info.get('name', ''),
#                         'email': st.session_state.personal_info.get('email', ''),
#                         'phone': st.session_state.personal_info.get('phone', ''),
#                         'linkedin': st.session_state.personal_info.get('linkedin', ''),
#                         'github': st.session_state.personal_info.get('github', ''),
#                         'portfolio': st.session_state.personal_info.get('portfolio', ''),
#                         'objective': st.session_state.personal_info.get('objective', '')
#                     },
#                     'education': [],
#                     'experience': [],
#                     'projects': [],
#                     'skills': {
#                         'programming': st.session_state.skills.get('programming', ''),
#                         'frameworks': st.session_state.skills.get('frameworks', ''),
#                         'tools': st.session_state.skills.get('tools', ''),
#                         'languages': st.session_state.skills.get('languages', ''),
#                         'certifications': st.session_state.skills.get('certifications', '')
#                     },
#                     'template': {
#                         'template': st.session_state.template_settings.get('template', 'simple'),
#                         'color': st.session_state.template_settings.get('color', 'blue'),
#                         'font': st.session_state.template_settings.get('font', 'Arial')
#                     },
#                     'metadata': {
#                         'generated_date': datetime.now().strftime("%Y-%m-%d %H:%M"),
#                         'resume_id': st.session_state.resume_id
#                     }
#                 }
                
#                 # Add education entries (only non-empty ones)
#                 for edu in st.session_state.education:
#                     if edu.get('institution') or edu.get('degree'):
#                         resume_data['education'].append({
#                             'institution': edu.get('institution', ''),
#                             'degree': edu.get('degree', ''),
#                             'gpa': edu.get('gpa', ''),
#                             'years': edu.get('years', ''),
#                             'location': edu.get('location', ''),
#                             'achievements': edu.get('achievements', '')
#                         })
                
#                 # Add experience entries (only non-empty ones)
#                 for exp in st.session_state.experience:
#                     if exp.get('company') or exp.get('position'):
#                         resume_data['experience'].append({
#                             'company': exp.get('company', ''),
#                             'position': exp.get('position', ''),
#                             'years': exp.get('years', ''),
#                             'location': exp.get('location', ''),
#                             'description': exp.get('description', '')
#                         })
                
#                 # Add project entries (only non-empty ones)
#                 for proj in st.session_state.projects:
#                     if proj.get('name'):
#                         resume_data['projects'].append({
#                             'name': proj.get('name', ''),
#                             'description': proj.get('description', ''),
#                             'technologies': proj.get('technologies', ''),
#                             'link': proj.get('link', '')
#                         })
                
#                 # Debug: Show original data
#                 with st.expander("📊 Original Resume Data", expanded=False):
#                     st.json({
#                         'summary_preview': resume_data['personal']['objective'][:100] + '...' if len(resume_data['personal']['objective']) > 100 else resume_data['personal']['objective'],
#                         'education_count': len(resume_data['education']),
#                         'experience_count': len(resume_data['experience']),
#                         'projects_count': len(resume_data['projects'])
#                     })
                
#                 # Apply AI enhancement if enabled
#                 if st.session_state.ai_enabled:
#                     with st.spinner("🤖 Enhancing resume with AI..."):
#                         original_objective = resume_data['personal']['objective']
#                         resume_data = apply_ai_enhancement(resume_data)
                        
#                         # Show what AI changed
#                         if resume_data.get('_ai_enhanced'):
#                             st.success("✅ AI enhancements applied successfully!")
                            
#                             with st.expander("🔍 View AI Improvements", expanded=True):
#                                 # Show summary changes
#                                 if original_objective != resume_data['personal']['objective']:
#                                     st.markdown("**Summary/Objective:**")
#                                     col1, col2 = st.columns(2)
#                                     with col1:
#                                         st.caption("Original:")
#                                         st.info(original_objective[:200] + '...' if len(original_objective) > 200 else original_objective)
#                                     with col2:
#                                         st.caption("AI Enhanced:")
#                                         st.success(resume_data['personal']['objective'][:200] + '...' if len(resume_data['personal']['objective']) > 200 else resume_data['personal']['objective'])
                                
#                                 # Show what was improved
#                                 st.markdown("**What was improved:**")
#                                 st.caption("• Professional grammar and wording")
#                                 st.caption("• Proper capitalization (BTech, CSE, etc.)")
#                                 st.caption("• Consistent bullet point formatting")
#                                 st.caption("• Skills organized professionally")
#                         else:
#                             st.info("ℹ️ Applied professional formatting to all text")
#                             with st.expander("🔍 View Manual Improvements", expanded=True):
#                                 st.markdown("**Manual improvements applied:**")
#                                 st.caption("• All text properly capitalized")
#                                 st.caption("• Technical terms corrected (BTech, CSE, React, etc.)")
#                                 st.caption("• Bullet points formatted consistently")
#                                 st.caption("• Grammar and spelling improved")
                
#                 # Generate LaTeX
#                 latex_content = fill_latex_template(resume_data)
                
#                 # Show LaTeX preview (first 1000 chars)
#                 with st.expander("👁️ Preview LaTeX Code (First 1000 chars)", expanded=False):
#                     preview = latex_content[:1000] + "..." if len(latex_content) > 1000 else latex_content
#                     st.code(preview, language="latex")
                
#                 # Create temp directory
#                 temp_dir = tempfile.mkdtemp()
#                 latex_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.tex")
#                 pdf_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.pdf")
                
#                 # Save LaTeX file
#                 with open(latex_file, 'w', encoding='utf-8') as f:
#                     f.write(latex_content)
                
#                 # Try to compile with tectonic
#                 try:
#                     # Test if tectonic exists
#                     test_result = subprocess.run(["tectonic", "--version"], 
#                                                 capture_output=True, text=True)
                    
#                     if test_result.returncode != 0:
#                         raise FileNotFoundError("Tectonic not found or not in PATH")
                    
#                     st.info("🔄 Compiling LaTeX to PDF...")
                    
#                     # Compile LaTeX to PDF
#                     compile_result = subprocess.run(
#                         ["tectonic", "-X", "compile", latex_file, "--outdir", temp_dir],
#                         capture_output=True,
#                         text=True,
#                         timeout=60
#                     )
                    
#                     if compile_result.returncode == 0 and os.path.exists(pdf_file):
#                         # SUCCESS!
#                         st.success("✅ Resume generated successfully!")
                        
#                         # Read PDF
#                         with open(pdf_file, "rb") as f:
#                             pdf_bytes = f.read()
                        
#                         # Create download button
#                         file_name = f"Resume_{st.session_state.personal_info['name'].replace(' ', '_')}.pdf"
#                         st.download_button(
#                             label="📥 Download PDF Resume",
#                             data=pdf_bytes,
#                             file_name=file_name,
#                             mime="application/pdf",
#                             use_container_width=True,
#                             type="primary"
#                         )
                        
#                         # Show success message
#                         st.balloons()
                        
#                         # Clean up temp directory
#                         try:
#                             shutil.rmtree(temp_dir)
#                         except:
#                             pass
                        
#                     else:
#                         st.error("❌ PDF compilation failed")
#                         with st.expander("🛠️ Compilation Error Details", expanded=False):
#                             st.text("STDOUT:")
#                             st.text(compile_result.stdout[-1000:] if compile_result.stdout else "No output")
#                             st.text("\nSTDERR:")
#                             st.text(compile_result.stderr[-1000:] if compile_result.stderr else "No errors")
                        
#                         # Offer LaTeX download as fallback
#                         st.download_button(
#                             label="📄 Download LaTeX File Instead",
#                             data=latex_content,
#                             file_name=f"resume_{st.session_state.resume_id}.tex",
#                             mime="text/plain",
#                             use_container_width=True
#                         )
                
#                 except FileNotFoundError:
#                     st.error("❌ Tectonic LaTeX engine not found")
#                     st.info("""
#                     **To compile the LaTeX file:**
                    
#                     1. **Install Tectonic:** https://tectonic-typesetting.github.io/
#                     2. **Or use Overleaf:** Upload the .tex file to overleaf.com
                    
#                     **Download the LaTeX file to compile manually:**
#                     """)
                    
#                     st.download_button(
#                         label="📄 Download LaTeX File",
#                         data=latex_content,
#                         file_name=f"resume_{st.session_state.resume_id}.tex",
#                         mime="text/plain",
#                         use_container_width=True,
#                         type="secondary"
#                     )
                
#                 except subprocess.TimeoutExpired:
#                     st.error("⏱️ Compilation timed out (60 seconds)")
#                     st.info("The LaTeX file is complex. Try with simpler data or download LaTeX file.")
                    
#                     st.download_button(
#                         label="📄 Download LaTeX File",
#                         data=latex_content,
#                         file_name=f"resume_{st.session_state.resume_id}.tex",
#                         mime="text/plain",
#                         use_container_width=True
#                     )
            
#             except Exception as e:
#                 st.error(f"❌ Error generating resume: {str(e)}")
#                 import traceback
#                 with st.expander("🔧 Technical Details for Debugging", expanded=False):
#                     st.code(traceback.format_exc())
    
#     # Additional options
#     st.markdown("---")
#     st.markdown("#### Additional Options")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         if st.button("📋 Test LaTeX Generation", use_container_width=True, type="secondary"):
#             # Simple test without compilation
#             try:
#                 test_data = {
#                     'personal': {
#                         'name': 'Test User',
#                         'email': 'test@example.com',
#                         'phone': '',
#                         'linkedin': '',
#                         'github': '',
#                         'portfolio': '',
#                         'objective': 'Test resume.'
#                     },
#                     'education': [{
#                         'institution': 'Test University',
#                         'degree': 'Test Degree',
#                         'gpa': '3.5',
#                         'years': '2020-2024',
#                         'location': 'Test City',
#                         'achievements': 'Test Achievement'
#                     }],
#                     'experience': [],
#                     'projects': [],
#                     'skills': {
#                         'programming': 'Python, Java',
#                         'frameworks': '',
#                         'tools': '',
#                         'languages': '',
#                         'certifications': ''
#                     },
#                     'template': {
#                         'template': 'simple',
#                         'color': 'blue',
#                         'font': 'Arial'
#                     },
#                     'metadata': {
#                         'generated_date': datetime.now().strftime("%Y-%m-%d %H:%M"),
#                         'resume_id': 'test123'
#                     }
#                 }
                
#                 latex_test = fill_latex_template(test_data)
#                 st.success("✅ LaTeX generation test successful!")
#                 with st.expander("View test LaTeX"):
#                     st.code(latex_test[:500] + "..." if len(latex_test) > 500 else latex_test, language="latex")
#             except Exception as e:
#                 st.error(f"Test failed: {e}")
    
#     with col2:
#         if st.button("🔄 New Resume Session", use_container_width=True, type="secondary"):
#             st.session_state.resume_id = str(uuid.uuid4())[:8]
#             st.success("New resume session created!")
#             st.info("Your previous data has been saved. Fill in new details.")

# # Debug info (hidden by default)
# with st.sidebar:
#     with st.expander("🔧 Debug Info", expanded=False):
#         st.caption(f"Resume ID: {st.session_state.resume_id}")
#         st.caption(f"AI Enabled: {st.session_state.ai_enabled}")
#         st.caption(f"AI Available: {is_ai_available()}")
        
#         # Test AI connection
#         if st.button("Test AI Connection"):
#             enhancer = get_enhancer()
#             if enhancer and enhancer.is_available():
#                 test_result = enhance_text_with_ai(
#                     "test sentence for ai",
#                     "test context",
#                     "general"
#                 )
#                 st.success(f"AI Working: {test_result[:50]}...")
#             else:
#                 st.error("AI Not Available")








# new 
# import streamlit as st

# # set_page_config MUST be the FIRST Streamlit command
# st.set_page_config(
#     page_title="College Resume Builder",
#     page_icon="🎓",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Now import other modules
# import os
# import subprocess
# import uuid
# import re
# from datetime import datetime
# import tempfile
# import shutil

# # Load environment variables
# from dotenv import load_dotenv
# load_dotenv()

# # Now import your utilities
# from utils.latex_generator import fill_latex_template, get_available_templates

# # IMPORTANT: Import AI enhancer safely with try-catch
# try:
#     from utils.ai_enhancer import get_enhancer, enhance_text_with_ai, is_ai_available
#     AI_AVAILABLE = True
# except Exception as e:
#     st.warning(f"⚠️ Note: AI features may be limited. Error: {str(e)[:100]}")
#     AI_AVAILABLE = True  # Still try to use AI, but handle gracefully

# # Custom CSS - This comes AFTER set_page_config
# st.markdown("""
# <style>
#     .main-header {
#         font-size: 2.5rem;
#         color: #1E3A8A;
#         text-align: center;
#         margin-bottom: 1rem;
#     }
#     .sub-header {
#         color: #4B5563;
#         text-align: center;
#         margin-bottom: 2rem;
#     }
#     .stButton button {
#         width: 100%;
#         border-radius: 8px;
#         font-weight: bold;
#     }
#     .stDownloadButton button {
#         background-color: #10B981 !important;
#         color: white !important;
#     }
#     .section-box {
#         padding: 1.5rem;
#         border-radius: 10px;
#         border: 1px solid #E5E7EB;
#         margin-bottom: 1rem;
#         background-color: #F9FAFB;
#     }
#     .ai-badge {
#         background-color: #DBEAFE;
#         color: #1E40AF;
#         padding: 0.2rem 0.5rem;
#         border-radius: 4px;
#         font-size: 0.8rem;
#         font-weight: bold;
#     }
#     .ai-improvement {
#         background-color: #F0F9FF;
#         border-left: 4px solid #3B82F6;
#         padding: 10px;
#         margin: 10px 0;
#         border-radius: 4px;
#     }
#     .warning-box {
#         background-color: #FEF3C7;
#         border-left: 4px solid #F59E0B;
#         padding: 10px;
#         margin: 10px 0;
#         border-radius: 4px;
#     }
# </style>
# """, unsafe_allow_html=True)

# def clean_skill_text(text):
#     """
#     Remove placeholder/documentation text from skills input.
#     Returns cleaned text or empty string if it's all placeholder.
#     """
#     if not text or not isinstance(text, str):
#         return ""
    
#     text = text.strip()
#     if not text:
#         return ""
    
#     # Common placeholder/documentation patterns
#     placeholder_patterns = [
#         r"here are (a few |several |some )?ways?",
#         r"option \d+:",
#         r"depending on the context",
#         r"recommended for (most|many)",
#         r"best for",
#         r"this format is",
#         r"table:",
#         r"\|\s*:?-+:?\s*\|",
#         r"markdown",
#         r"format as",
#         r"skills? listing",
#         r"depending on whether",
#         r"concise( list)?",
#         r"professional list",
#         r"for example:",
#         r"example:",
#         r"e\.g\.",
#         r"such as:",
#         r"category\s*\|",
#         r"skills?\s*\|",
#     ]
    
#     # Check if this looks like documentation/placeholder
#     lines = text.split('\n')
#     cleaned_lines = []
    
#     for line in lines:
#         line = line.strip()
#         if not line:
#             continue
        
#         # Check if line contains placeholder patterns
#         is_placeholder = False
#         for pattern in placeholder_patterns:
#             if re.search(pattern, line, re.IGNORECASE):
#                 is_placeholder = True
#                 break
        
#         if is_placeholder:
#             continue
        
#         # Skip separator lines
#         if line in ['---', '***', '___', '========']:
#             continue
        
#         # Keep lines that look like actual skills/content
#         if line and len(line) > 1:
#             # Remove any remaining markdown formatting
#             line = re.sub(r'^[#*\-•]\s*', '', line)
#             line = re.sub(r'\|\s*', '', line)
#             line = line.strip()
#             if line:
#                 cleaned_lines.append(line)
    
#     result = '\n'.join(cleaned_lines).strip()
#     return result

# def manual_text_improvement(text):
#     """Manually improve text when AI fails - FIXED VERSION"""
#     if not text or not text.strip():
#         return text
    
#     # FIRST: Clean placeholder/documentation text
#     text = clean_skill_text(text)
#     if not text:
#         return ""
    
#     # Common fixes dictionary - WITH LaTeX ESCAPING for #
#     fixes = {
#         'btech': 'BTech',
#         'cse': 'CSE', 
#         'cs': 'Computer Science',
#         'ai': 'AI',
#         'ml': 'Machine Learning',
#         'gpa': 'GPA',
#         'html': 'HTML',
#         'css': 'CSS',
#         'js': 'JavaScript',
#         'javascript': 'JavaScript',
#         'sql': 'SQL',
#         'nosql': 'NoSQL',
#         'mongodb': 'MongoDB',
#         'express': 'Express.js',
#         'nodejs': 'Node.js',
#         'node': 'Node.js',
#         'react': 'React',
#         'python': 'Python',
#         'java': 'Java',
#         'c++': 'C++',
#         'c#': 'C\\#',  # ESCAPED for LaTeX!
#         'c': 'C',
#         'github': 'GitHub',
#         'linkedin': 'LinkedIn',
#         'vscode': 'VS Code',
#         'vs code': 'VS Code',
#         'pycharm': 'PyCharm',
#         'english': 'English',
#         'hindi': 'Hindi',
#         'punjabi': 'Punjabi',
#         'tdp': 'TDP',
#         'optum': 'Optum',
#         'srt': 'SRT',
#         'gurugram': 'Gurugram',
#         'bhubaneshwar': 'Bhubaneshwar',
#         'odisha': 'Odisha',
#         'kit': 'KIIT',
#         'kiit': 'KIIT',
#         'streamlit': 'Streamlit',
#         'langchain': 'LangChain',
#         'chromadb': 'ChromaDB',
#         'pypdf2': 'PyPDF2',
#         'beautifulsoup': 'BeautifulSoup',
#         'gemini': 'Gemini',
#         'jframe': 'JFrame',
#         'mysql': 'MySQL',
#         'canva': 'Canva',
#         'aws': 'AWS',
#         'docker': 'Docker',
#         'git': 'Git',
#     }
    
#     lines = text.split('\n')
#     improved_lines = []
    
#     for line in lines:
#         line = line.strip()
#         if not line:
#             continue
        
#         # Convert to bullet points if starts with dash
#         if line.startswith('-') and not line.startswith('--'):
#             line = '• ' + line[1:].strip()
        
#         # Fix personal pronouns
#         line = re.sub(r'\bi\b', 'I', line, flags=re.IGNORECASE)
#         line = re.sub(r"\bi'm\b", "I'm", line, flags=re.IGNORECASE)
#         line = re.sub(r"\bi've\b", "I've", line, flags=re.IGNORECASE)
#         line = re.sub(r"\bi'll\b", "I'll", line, flags=re.IGNORECASE)
        
#         # Apply fixes - also escape LaTeX special characters
#         for wrong, right in fixes.items():
#             line = line.replace(wrong, right)
#             line = line.replace(wrong.capitalize(), right)
#             line = line.replace(wrong.upper(), right)
        
#         # Escape other LaTeX special characters
#         latex_specials = {
#             '#': '\\#',
#             '$': '\\$',
#             '%': '\\%',
#             '&': '\\&',
#             '_': '\\_',
#             '{': '\\{',
#             '}': '\\}',
#         }
        
#         for char, escaped in latex_specials.items():
#             line = line.replace(char, escaped)
        
#         # Capitalize first letter of sentence
#         if line and line[0].islower():
#             line = line[0].upper() + line[1:]
        
#         # Capitalize after bullet
#         if line.startswith('•') and len(line) > 2 and line[2].islower():
#             line = line[:2] + line[2].upper() + line[3:]
        
#         improved_lines.append(line)
    
#     result = '\n'.join(improved_lines)
    
#     # Special handling for comma-separated lists (skills)
#     if ',' in result and len(result.split('\n')) == 1:
#         items = [item.strip() for item in result.split(',')]
#         cleaned_items = []
#         for item in items:
#             if item:
#                 # Remove any leftover markdown
#                 item = re.sub(r'^[#*\-•]\s*', '', item)
#                 item = item.strip()
#                 # Capitalize first letter
#                 if item and item[0].islower():
#                     item = item[0].upper() + item[1:]
#                 cleaned_items.append(item)
#         result = ', '.join(filter(None, cleaned_items))
    
#     # Remove any double spaces
#     result = re.sub(r'\s{2,}', ' ', result)
    
#     return result

# def safe_enhance_text_with_ai(text, context="", enhancement_type=""):
#     """Safely call AI enhancement with error handling"""
#     try:
#         if AI_AVAILABLE:
#             return enhance_text_with_ai(text, context, enhancement_type)
#     except Exception as e:
#         pass  # Silently fall back to manual improvement
#     return manual_text_improvement(text)

# def apply_ai_enhancement(resume_data, ai_enabled=True):
#     """
#     Apply AI enhancement to ALL resume sections with safety
#     """
#     if not ai_enabled:
#         return apply_manual_improvements(resume_data)
    
#     try:
#         # Store original for comparison
#         original_data = {
#             'summary': resume_data['personal']['objective'],
#             'experience': [exp['description'] for exp in resume_data['experience'] if exp.get('description')],
#             'projects': [proj['description'] for proj in resume_data['projects'] if proj.get('description')]
#         }
        
#         # Try to get enhancer
#         enhancer = None
#         if AI_AVAILABLE:
#             try:
#                 enhancer = get_enhancer()
#             except:
#                 pass
        
#         # 1. Enhance summary/objective
#         if resume_data['personal']['objective'] and resume_data['personal']['objective'].strip():
#             if enhancer and hasattr(enhancer, 'is_available') and enhancer.is_available():
#                 try:
#                     enhanced_summary = enhancer.enhance_text(
#                         resume_data['personal']['objective'],
#                         context="Professional resume summary for college student",
#                         enhancement_type="summary"
#                     )
#                     if enhanced_summary and enhanced_summary != resume_data['personal']['objective']:
#                         resume_data['personal']['objective'] = enhanced_summary
#                 except:
#                     resume_data['personal']['objective'] = manual_text_improvement(resume_data['personal']['objective'])
#             else:
#                 resume_data['personal']['objective'] = manual_text_improvement(resume_data['personal']['objective'])
        
#         # 2. Apply MANUAL improvements to ALL text (always do this)
#         resume_data = apply_manual_improvements(resume_data)
        
#         # Check if any changes were made by AI
#         changes_made = (
#             original_data['summary'] != resume_data['personal']['objective'] or
#             any(orig != exp['description'] for orig, exp in zip(original_data['experience'], resume_data['experience']) if exp.get('description')) or
#             any(orig != proj['description'] for orig, proj in zip(original_data['projects'], resume_data['projects']) if proj.get('description'))
#         )
        
#         resume_data['_ai_enhanced'] = changes_made
        
#         return resume_data
        
#     except Exception as e:
#         # Fall back completely to manual improvements
#         return apply_manual_improvements(resume_data)

# def apply_manual_improvements(resume_data):
#     """Apply manual text improvements to all fields"""
#     # Personal info
#     resume_data['personal']['objective'] = manual_text_improvement(resume_data['personal']['objective'])
    
#     # Education
#     for edu in resume_data['education']:
#         for key in ['institution', 'degree', 'location', 'achievements']:
#             if key in edu and edu[key]:
#                 edu[key] = manual_text_improvement(edu[key])
    
#     # Experience
#     for exp in resume_data['experience']:
#         for key in ['company', 'position', 'location', 'description']:
#             if key in exp and exp[key]:
#                 exp[key] = manual_text_improvement(exp[key])
    
#     # Projects
#     for proj in resume_data['projects']:
#         for key in ['name', 'description', 'technologies']:
#             if key in proj and proj[key]:
#                 proj[key] = manual_text_improvement(proj[key])
    
#     # Skills - CLEAN FIRST, then improve
#     for skill_type in resume_data['skills']:
#         if resume_data['skills'][skill_type]:
#             # Clean placeholder text first
#             cleaned = clean_skill_text(resume_data['skills'][skill_type])
#             # Then apply manual improvements
#             resume_data['skills'][skill_type] = manual_text_improvement(cleaned)
    
#     return resume_data

# # Initialize session state
# def init_session_state():
#     if 'resume_id' not in st.session_state:
#         st.session_state.resume_id = str(uuid.uuid4())[:8]
    
#     # Personal Info
#     if 'personal_info' not in st.session_state:
#         st.session_state.personal_info = {
#             'name': '',
#             'email': '',
#             'phone': '',
#             'linkedin': '',
#             'github': '',
#             'portfolio': '',
#             'objective': ''
#         }
    
#     # Education
#     if 'education' not in st.session_state:
#         st.session_state.education = [{
#             'institution': '',
#             'degree': '',
#             'gpa': '',
#             'years': '',
#             'location': '',
#             'achievements': ''
#         }]
    
#     # Experience
#     if 'experience' not in st.session_state:
#         st.session_state.experience = [{
#             'company': '',
#             'position': '',
#             'years': '',
#             'location': '',
#             'description': ''
#         }]
    
#     # Projects
#     if 'projects' not in st.session_state:
#         st.session_state.projects = [{
#             'name': '',
#             'description': '',
#             'technologies': '',
#             'link': ''
#         }]
    
#     # Skills
#     if 'skills' not in st.session_state:
#         st.session_state.skills = {
#             'programming': '',
#             'frameworks': '',
#             'tools': '',
#             'languages': '',
#             'certifications': ''
#         }
    
#     # Template settings
#     if 'template_settings' not in st.session_state:
#         st.session_state.template_settings = {
#             'template': 'simple',
#             'color': 'blue',
#             'font': 'Arial'
#         }
    
#     # AI settings - ENABLED BY DEFAULT
#     if 'ai_enabled' not in st.session_state:
#         st.session_state.ai_enabled = True
    
#     if 'ai_strength' not in st.session_state:
#         st.session_state.ai_strength = 2

# init_session_state()

# # Title and Header
# st.markdown('<h1 class="main-header">🎓 College Resume Builder</h1>', unsafe_allow_html=True)
# st.markdown('<p class="sub-header">Create professional LaTeX resumes in minutes • AI-powered enhancements</p>', unsafe_allow_html=True)

# # Sidebar
# with st.sidebar:
#     st.image("https://img.icons8.com/color/96/000000/resume.png", width=80)
#     st.markdown("### Resume Settings")
    
#     # Template selection
#     try:
#         templates = get_available_templates()
#         if templates:
#             selected_template = st.selectbox(
#                 "📄 Template Style",
#                 list(templates.keys()),
#                 format_func=lambda x: templates[x]['name'],
#                 index=0,
#                 key="sidebar_template_select"
#             )
#             st.session_state.template_settings['template'] = selected_template
#     except:
#         st.error("Error loading templates")
    
#     # Color scheme
#     colors = {
#         'blue': 'Professional Blue',
#         'navy': 'Deep Navy',
#         'green': 'Forest Green',
#         'purple': 'Royal Purple',
#         'red': 'Crimson Red',
#         'black': 'Classic Black'
#     }
#     selected_color = st.selectbox(
#         "🎨 Color Theme",
#         list(colors.keys()),
#         format_func=lambda x: colors[x],
#         index=0,
#         key="sidebar_color_select"
#     )
#     st.session_state.template_settings['color'] = selected_color
    
#     # Font selection
#     fonts = ['Arial', 'Times New Roman', 'Helvetica', 'Palatino', 'Computer Modern']
#     selected_font = st.selectbox("🔤 Font Family", fonts, index=0, key="sidebar_font_select")
#     st.session_state.template_settings['font'] = selected_font
    
#     st.divider()
    
#     # AI Settings - ENABLED!
#     st.markdown("### 🤖 AI Assistant")
    
#     ai_enabled = st.toggle("Enable AI Features", value=True, help="AI will automatically enhance all text when generating PDF", key="sidebar_ai_toggle")
#     st.session_state.ai_enabled = ai_enabled
    
#     if ai_enabled:
#         st.success("✅ AI enhancement enabled")
        
#         ai_strength = st.select_slider(
#             "AI Enhancement Level",
#             options=[1, 2, 3],
#             value=2,
#             format_func=lambda x: {1: "Light", 2: "Medium", 3: "Strong"}[x],
#             key="sidebar_ai_strength"
#         )
#         st.session_state.ai_strength = ai_strength
        
#         st.caption("💡 AI will automatically:")
#         st.caption("• Improve grammar & wording")
#         st.caption("• Format bullet points professionally")
#         st.caption("• Capitalize all text properly")
#         st.caption("• Suggest better phrasing")
#     else:
#         st.info("ℹ️ AI enhancement disabled")
    
#     st.divider()
    
#     # Quick Actions
#     st.markdown("### ⚡ Quick Actions")
    
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("🔄 Reset Form", use_container_width=True, key="sidebar_reset_btn"):
#             for key in list(st.session_state.keys()):
#                 if key != 'resume_id':
#                     del st.session_state[key]
#             init_session_state()
#             st.rerun()
    
#     with col2:
#         if st.button("📋 Example Data", use_container_width=True, key="sidebar_example_btn"):
#             # Fill with example data
#             st.session_state.personal_info = {
#                 'name': 'John Doe',
#                 'email': 'john.doe@college.edu',
#                 'phone': '+1 (123) 456-7890',
#                 'linkedin': 'linkedin.com/in/johndoe',
#                 'github': 'github.com/johndoe',
#                 'portfolio': 'johndoe.dev',
#                 'objective': 'Computer Science student with expertise in full-stack development and machine learning. Seeking internship opportunities to apply technical skills in real-world projects.'
#             }
#             st.session_state.education = [{
#                 'institution': 'University of Technology',
#                 'degree': 'B.Tech in Computer Science',
#                 'gpa': '3.8/4.0',
#                 'years': '2021 - 2025',
#                 'location': 'City, State',
#                 'achievements': 'Dean\'s List, Academic Scholarship'
#             }]
#             st.session_state.experience = [{
#                 'company': 'Tech Company Inc.',
#                 'position': 'Software Developer Intern',
#                 'years': 'Jun 2023 - Aug 2023',
#                 'location': 'Remote',
#                 'description': '• Developed web applications using React and Node.js\n• Implemented REST APIs and database schemas\n• Collaborated with team using Git and Agile methodology'
#             }]
#             st.session_state.projects = [{
#                 'name': 'E-commerce Website',
#                 'description': '• Built full-stack e-commerce platform with user authentication\n• Integrated payment gateway and inventory management\n• Deployed on AWS with CI/CD pipeline',
#                 'technologies': 'React, Node.js, MongoDB, AWS',
#                 'link': 'github.com/johndoe/ecommerce'
#             }]
#             st.session_state.skills = {
#                 'programming': 'Python, Java, JavaScript, C++, SQL',
#                 'frameworks': 'React, Node.js, TensorFlow, Django, Spring Boot',
#                 'tools': 'Git, Docker, AWS, VS Code, JIRA',
#                 'languages': 'English (Fluent), Spanish (Intermediate)',
#                 'certifications': 'AWS Certified Developer, Google Data Analytics'
#             }
#             st.rerun()

# # Main Content - Tabs
# tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
#     "👤 Personal", "🎓 Education", "💼 Experience", 
#     "🚀 Projects", "🛠️ Skills", "📄 Generate"
# ])

# # Tab 1: Personal Information
# with tab1:
#     st.markdown("### 👤 Personal Information")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.session_state.personal_info['name'] = st.text_input(
#             "Full Name *",
#             value=st.session_state.personal_info['name'],
#             placeholder="John Doe",
#             key="personal_name"
#         )
        
#         st.session_state.personal_info['email'] = st.text_input(
#             "Email *",
#             value=st.session_state.personal_info['email'],
#             placeholder="john.doe@college.edu",
#             key="personal_email"
#         )
        
#         st.session_state.personal_info['phone'] = st.text_input(
#             "Phone",
#             value=st.session_state.personal_info['phone'],
#             placeholder="+1 (123) 456-7890",
#             key="personal_phone"
#         )
    
#     with col2:
#         st.session_state.personal_info['linkedin'] = st.text_input(
#             "LinkedIn URL",
#             value=st.session_state.personal_info['linkedin'],
#             placeholder="linkedin.com/in/username",
#             key="personal_linkedin"
#         )
        
#         st.session_state.personal_info['github'] = st.text_input(
#             "GitHub URL",
#             value=st.session_state.personal_info['github'],
#             placeholder="github.com/username",
#             key="personal_github"
#         )
        
#         st.session_state.personal_info['portfolio'] = st.text_input(
#             "Portfolio Website",
#             value=st.session_state.personal_info['portfolio'],
#             placeholder="yourportfolio.dev",
#             key="personal_portfolio"
#         )
    
#     # Professional Summary with AI Enhancement
#     st.markdown("### 📝 Professional Summary")
    
#     summary_col1, summary_col2 = st.columns([4, 1])
#     with summary_col1:
#         objective = st.text_area(
#             "Write a brief professional summary (2-3 sentences)",
#             value=st.session_state.personal_info['objective'],
#             height=120,
#             placeholder="Describe your career goals, key skills, and what you're seeking...",
#             key="personal_objective"
#         )
#     with summary_col2:
#         if st.session_state.ai_enabled and objective.strip():
#             if st.button("✨ Enhance", key="personal_enhance_summary", use_container_width=True):
#                 with st.spinner("AI is enhancing..."):
#                     try:
#                         enhanced = safe_enhance_text_with_ai(
#                             objective,
#                             context="Resume summary for college student",
#                             enhancement_type="summary"
#                         )
#                         if enhanced and enhanced != objective:
#                             st.session_state.personal_info['objective'] = enhanced
#                             st.success("Summary enhanced!")
#                             st.rerun()
#                         else:
#                             st.warning("No changes made")
#                     except Exception as e:
#                         st.error(f"AI enhancement failed: {str(e)[:50]}")
    
#     st.session_state.personal_info['objective'] = objective

# # Tab 2: Education (WITH AI buttons)
# with tab2:
#     st.markdown("### 🎓 Education")
    
#     for i, edu in enumerate(st.session_state.education):
#         with st.expander(f"Education {i+1}", expanded=i==0):
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 st.session_state.education[i]['institution'] = st.text_input(
#                     f"Institution {i+1} *",
#                     value=edu['institution'],
#                     key=f"edu_inst_{i}",
#                     placeholder="University Name"
#                 )
                
#                 st.session_state.education[i]['degree'] = st.text_input(
#                     f"Degree {i+1} *",
#                     value=edu['degree'],
#                     key=f"edu_degree_{i}",
#                     placeholder="B.Tech in Computer Science"
#                 )
                
#                 st.session_state.education[i]['gpa'] = st.text_input(
#                     f"GPA {i+1}",
#                     value=edu['gpa'],
#                     key=f"edu_gpa_{i}",
#                     placeholder="3.8/4.0"
#                 )
            
#             with col2:
#                 st.session_state.education[i]['years'] = st.text_input(
#                     f"Years {i+1} *",
#                     value=edu['years'],
#                     key=f"edu_years_{i}",
#                     placeholder="2021 - 2025"
#                 )
                
#                 st.session_state.education[i]['location'] = st.text_input(
#                     f"Location {i+1}",
#                     value=edu['location'],
#                     key=f"edu_location_{i}",
#                     placeholder="City, State"
#                 )
            
#             # Achievements with AI help
#             achievement_col1, achievement_col2 = st.columns([4, 1])
#             with achievement_col1:
#                 achievements = st.text_area(
#                     f"Achievements & Awards {i+1}",
#                     value=edu['achievements'],
#                     key=f"edu_achievements_{i}",
#                     height=80,
#                     placeholder="Dean's List, Scholarships, Honors, etc."
#                 )
#             with achievement_col2:
#                 if st.session_state.ai_enabled and achievements.strip():
#                     if st.button("✨ Enhance", key=f"edu_enhance_achievements_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     achievements,
#                                     context="Academic achievements for resume",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != achievements:
#                                     st.session_state.education[i]['achievements'] = enhanced
#                                     st.success("Achievements enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("No changes made")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.education[i]['achievements'] = achievements
    
#     # Add/Remove Education buttons - FIXED WITH UNIQUE KEYS
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Education", use_container_width=True, key="edu_add_btn"):
#             st.session_state.education.append({
#                 'institution': '',
#                 'degree': '',
#                 'gpa': '',
#                 'years': '',
#                 'location': '',
#                 'achievements': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.education) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="edu_remove_btn"):
#                 st.session_state.education.pop()
#                 st.rerun()

# # Tab 3: Experience (WITH AI buttons)
# with tab3:
#     st.markdown("### 💼 Work Experience")
    
#     for i, exp in enumerate(st.session_state.experience):
#         with st.expander(f"Experience {i+1}", expanded=i==0):
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 st.session_state.experience[i]['company'] = st.text_input(
#                     f"Company {i+1} *",
#                     value=exp['company'],
#                     key=f"exp_company_{i}",
#                     placeholder="Company Name"
#                 )
                
#                 st.session_state.experience[i]['position'] = st.text_input(
#                     f"Position {i+1} *",
#                     value=exp['position'],
#                     key=f"exp_position_{i}",
#                     placeholder="Software Developer Intern"
#                 )
            
#             with col2:
#                 st.session_state.experience[i]['years'] = st.text_input(
#                     f"Duration {i+1} *",
#                     value=exp['years'],
#                     key=f"exp_years_{i}",
#                     placeholder="Jun 2023 - Aug 2023"
#                 )
                
#                 st.session_state.experience[i]['location'] = st.text_input(
#                     f"Location {i+1}",
#                     value=exp['location'],
#                     key=f"exp_location_{i}",
#                     placeholder="Remote / City, State"
#                 )
            
#             # Description with AI enhancement
#             desc_col1, desc_col2 = st.columns([4, 1])
#             with desc_col1:
#                 description = st.text_area(
#                     f"Responsibilities & Achievements {i+1} *",
#                     value=exp['description'],
#                     key=f"exp_description_{i}",
#                     height=100,
#                     placeholder="• Developed features using Python and React\n• Optimized database queries improving performance by 30%\n• Collaborated with team using Agile methodology"
#                 )
#             with desc_col2:
#                 if st.session_state.ai_enabled and description.strip():
#                     if st.button("✨ Enhance", key=f"exp_enhance_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     description,
#                                     context=f"{exp['position']} at {exp['company']}",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != description:
#                                     st.session_state.experience[i]['description'] = enhanced
#                                     st.success("Experience enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("No changes made")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.experience[i]['description'] = description
    
#     # Add/Remove Experience buttons - FIXED WITH UNIQUE KEYS
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Experience", use_container_width=True, key="exp_add_btn"):
#             st.session_state.experience.append({
#                 'company': '',
#                 'position': '',
#                 'years': '',
#                 'location': '',
#                 'description': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.experience) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="exp_remove_btn"):
#                 st.session_state.experience.pop()
#                 st.rerun()

# # Tab 4: Projects (WITH AI buttons)
# with tab4:
#     st.markdown("### 🚀 Projects")
    
#     for i, proj in enumerate(st.session_state.projects):
#         with st.expander(f"Project {i+1}", expanded=i==0):
#             st.session_state.projects[i]['name'] = st.text_input(
#                 f"Project Name {i+1} *",
#                 value=proj['name'],
#                 key=f"proj_name_{i}",
#                 placeholder="E-commerce Website"
#             )
            
#             # Description with AI enhancement
#             desc_col1, desc_col2 = st.columns([4, 1])
#             with desc_col1:
#                 description = st.text_area(
#                     f"Project Description {i+1} *",
#                     value=proj['description'],
#                     key=f"proj_desc_{i}",
#                     height=100,
#                     placeholder="• Built full-stack e-commerce platform with React and Node.js\n• Implemented user authentication and payment gateway\n• Deployed on AWS with CI/CD pipeline"
#                 )
#             with desc_col2:
#                 if st.session_state.ai_enabled and description.strip():
#                     if st.button("✨ Enhance", key=f"proj_enhance_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     description,
#                                     context=f"Project: {proj['name']}",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != description:
#                                     st.session_state.projects[i]['description'] = enhanced
#                                     st.success("Project description enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("No changes made")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.projects[i]['description'] = description
            
#             col1, col2 = st.columns(2)
#             with col1:
#                 st.session_state.projects[i]['technologies'] = st.text_input(
#                     f"Technologies Used {i+1}",
#                     value=proj['technologies'],
#                     key=f"proj_tech_{i}",
#                     placeholder="React, Node.js, MongoDB, AWS"
#                 )
#             with col2:
#                 st.session_state.projects[i]['link'] = st.text_input(
#                     f"Project Link {i+1}",
#                     value=proj['link'],
#                     key=f"proj_link_{i}",
#                     placeholder="github.com/username/project"
#                 )
    
#     # Add/Remove Project buttons - FIXED WITH UNIQUE KEYS
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Project", use_container_width=True, key="proj_add_btn"):
#             st.session_state.projects.append({
#                 'name': '',
#                 'description': '',
#                 'technologies': '',
#                 'link': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.projects) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="proj_remove_btn"):
#                 st.session_state.projects.pop()
#                 st.rerun()

# # Tab 5: Skills
# with tab5:
#     st.markdown("### 🛠️ Skills & Certifications")
    
#     # Warning about placeholder text
#     if any('here are' in str(v).lower() for v in st.session_state.skills.values()):
#         st.markdown("""
#         <div class="warning-box">
#         ⚠️ <strong>Important:</strong> Please enter ONLY your actual skills. 
#         Do NOT copy AI-generated examples or placeholder text. 
#         Format: <code>Python, Java, React, Node.js</code>
#         </div>
#         """, unsafe_allow_html=True)
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.markdown("#### 💻 Technical Skills")
        
#         programming = st.text_area(
#             "Programming Languages",
#             value=st.session_state.skills['programming'],
#             height=80,
#             placeholder="Python, Java, JavaScript, C++, SQL",
#             key="skills_programming"
#         )
#         st.session_state.skills['programming'] = programming
        
#         frameworks = st.text_area(
#             "Frameworks & Libraries",
#             value=st.session_state.skills['frameworks'],
#             height=80,
#             placeholder="React, Node.js, TensorFlow, Django, Spring Boot",
#             key="skills_frameworks"
#         )
#         st.session_state.skills['frameworks'] = frameworks
        
#         tools = st.text_area(
#             "Tools & Platforms",
#             value=st.session_state.skills['tools'],
#             height=80,
#             placeholder="Git, Docker, AWS, VS Code, JIRA",
#             key="skills_tools"
#         )
#         st.session_state.skills['tools'] = tools
    
#     with col2:
#         st.markdown("#### 📚 Other Skills")
        
#         languages = st.text_area(
#             "Languages",
#             value=st.session_state.skills['languages'],
#             height=80,
#             placeholder="English (Fluent), Spanish (Intermediate), Hindi (Native)",
#             key="skills_languages"
#         )
#         st.session_state.skills['languages'] = languages
        
#         certifications = st.text_area(
#             "Certifications",
#             value=st.session_state.skills['certifications'],
#             height=80,
#             placeholder="AWS Certified Developer, Google Data Analytics, Scrum Master",
#             key="skills_certifications"
#         )
#         st.session_state.skills['certifications'] = certifications
        
#         # AI skill suggestion
#         if st.session_state.ai_enabled:
#             if st.button("💡 Suggest Skills", use_container_width=True, key="skills_suggest_btn"):
#                 education = st.session_state.education[0]['degree'] if st.session_state.education else "Computer Science"
#                 with st.spinner("AI is suggesting skills..."):
#                     try:
#                         if AI_AVAILABLE:
#                             enhancer = get_enhancer()
#                             if enhancer and enhancer.is_available():
#                                 prompt = f"""Suggest ONLY actual skills (not instructions) for a {education} student.
#                                 Return ONLY a comma-separated list of 5-8 relevant skills.
#                                 Format: Skill1, Skill2, Skill3"""
                                
#                                 response = enhancer.model.generate_content(prompt)
#                                 suggested = response.text.strip()
                                
#                                 # Clean the AI suggestion
#                                 suggested = clean_skill_text(suggested)
                                
#                                 if suggested:
#                                     st.markdown("#### 🤖 Suggested Skills:")
#                                     st.info(suggested)
                                    
#                                     # Option to apply suggestions
#                                     if st.button("Apply to Programming Skills", key="skills_apply_suggestions_btn"):
#                                         st.session_state.skills['programming'] = suggested
#                                         st.success("Skills applied!")
#                                         st.rerun()
#                     except Exception as e:
#                         st.warning(f"Could not fetch AI suggestions")

# # Tab 6: Generate Resume
# with tab6:
#     st.markdown("### 📄 Generate & Download Resume")
    
#     # Validation
#     required_fields = [
#         (st.session_state.personal_info['name'], "Full Name"),
#         (st.session_state.personal_info['email'], "Email"),
#     ]
    
#     missing_fields = [field for value, field in required_fields if not value.strip()]
    
#     if missing_fields:
#         st.error(f"⚠️ Please fill: {', '.join(missing_fields)}")
    
#     # Show AI status
#     if st.session_state.ai_enabled:
#         ai_status = "✅ AI Enhancement: **ENABLED**"
#         ai_help = "Your resume will be automatically enhanced with AI before generation."
#     else:
#         ai_status = "⚠️ AI Enhancement: **DISABLED**"
#         ai_help = "Enable AI in sidebar for automatic improvements."
    
#     st.markdown(f"""
#     <div class="ai-improvement">
#     <strong>{ai_status}</strong><br>
#     <small>{ai_help}</small>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Generate button - FIXED WITH UNIQUE KEY
#     if st.button("🚀 Generate Resume PDF", type="primary", use_container_width=True, disabled=bool(missing_fields), key="generate_pdf_btn"):
#         with st.spinner("Generating your professional resume..."):
#             try:
#                 # Prepare data
#                 resume_data = {
#                     'personal': {
#                         'name': st.session_state.personal_info.get('name', ''),
#                         'email': st.session_state.personal_info.get('email', ''),
#                         'phone': st.session_state.personal_info.get('phone', ''),
#                         'linkedin': st.session_state.personal_info.get('linkedin', ''),
#                         'github': st.session_state.personal_info.get('github', ''),
#                         'portfolio': st.session_state.personal_info.get('portfolio', ''),
#                         'objective': st.session_state.personal_info.get('objective', '')
#                     },
#                     'education': [],
#                     'experience': [],
#                     'projects': [],
#                     'skills': {
#                         'programming': st.session_state.skills.get('programming', ''),
#                         'frameworks': st.session_state.skills.get('frameworks', ''),
#                         'tools': st.session_state.skills.get('tools', ''),
#                         'languages': st.session_state.skills.get('languages', ''),
#                         'certifications': st.session_state.skills.get('certifications', '')
#                     },
#                     'template': {
#                         'template': st.session_state.template_settings.get('template', 'simple'),
#                         'color': st.session_state.template_settings.get('color', 'blue'),
#                         'font': st.session_state.template_settings.get('font', 'Arial')
#                     },
#                     'metadata': {
#                         'generated_date': datetime.now().strftime("%Y-%m-%d %H:%M"),
#                         'resume_id': st.session_state.resume_id
#                     }
#                 }
                
#                 # Add education entries
#                 for edu in st.session_state.education:
#                     if edu.get('institution') or edu.get('degree'):
#                         resume_data['education'].append({
#                             'institution': edu.get('institution', ''),
#                             'degree': edu.get('degree', ''),
#                             'gpa': edu.get('gpa', ''),
#                             'years': edu.get('years', ''),
#                             'location': edu.get('location', ''),
#                             'achievements': edu.get('achievements', '')
#                         })
                
#                 # Add experience entries
#                 for exp in st.session_state.experience:
#                     if exp.get('company') or exp.get('position'):
#                         resume_data['experience'].append({
#                             'company': exp.get('company', ''),
#                             'position': exp.get('position', ''),
#                             'years': exp.get('years', ''),
#                             'location': exp.get('location', ''),
#                             'description': exp.get('description', '')
#                         })
                
#                 # Add project entries
#                 for proj in st.session_state.projects:
#                     if proj.get('name'):
#                         resume_data['projects'].append({
#                             'name': proj.get('name', ''),
#                             'description': proj.get('description', ''),
#                             'technologies': proj.get('technologies', ''),
#                             'link': proj.get('link', '')
#                         })
                
#                 # Apply AI enhancement if enabled
#                 if st.session_state.ai_enabled:
#                     with st.spinner("🤖 Enhancing resume with AI..."):
#                         resume_data = apply_ai_enhancement(resume_data, ai_enabled=True)
                        
#                         if resume_data.get('_ai_enhanced'):
#                             st.success("✅ AI enhancements applied!")
#                         else:
#                             st.info("ℹ️ Applied professional formatting to all text")
#                 else:
#                     with st.spinner("Applying professional formatting..."):
#                         resume_data = apply_manual_improvements(resume_data)
                
#                 # Generate LaTeX
#                 latex_content = fill_latex_template(resume_data)
                
#                 # Show preview
#                 with st.expander("👁️ LaTeX Preview", expanded=False):
#                     st.code(latex_content[:500] + "..." if len(latex_content) > 500 else latex_content, language="latex")
                
#                 # Create temp directory
#                 temp_dir = tempfile.mkdtemp()
#                 latex_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.tex")
#                 pdf_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.pdf")
                
#                 # Save LaTeX file
#                 with open(latex_file, 'w', encoding='utf-8') as f:
#                     f.write(latex_content)
                
#                 # Try to compile with tectonic
#                 try:
#                     # Check if tectonic exists
#                     try:
#                         subprocess.run(["tectonic", "--version"], capture_output=True, check=True)
#                         tectonic_exists = True
#                     except:
#                         tectonic_exists = False
                    
#                     if not tectonic_exists:
#                         raise FileNotFoundError("Tectonic not found")
                    
#                     st.info("🔄 Compiling LaTeX to PDF...")
                    
#                     # Compile
#                     result = subprocess.run(
#                         ["tectonic", "-X", "compile", latex_file, "--outdir", temp_dir],
#                         capture_output=True,
#                         text=True,
#                         timeout=30
#                     )
                    
#                     if result.returncode == 0 and os.path.exists(pdf_file):
#                         # Read PDF
#                         with open(pdf_file, "rb") as f:
#                             pdf_bytes = f.read()
                        
#                         # Create filename
#                         file_name = f"Resume_{st.session_state.personal_info['name'].replace(' ', '_')}.pdf"
                        
#                         # SUCCESS
#                         st.success("✅ Resume generated successfully!")
                        
#                         # Download button
#                         st.download_button(
#                             label="📥 Download PDF Resume",
#                             data=pdf_bytes,
#                             file_name=file_name,
#                             mime="application/pdf",
#                             use_container_width=True,
#                             type="primary",
#                             key="download_pdf_btn"
#                         )
                        
#                         # Cleanup
#                         try:
#                             shutil.rmtree(temp_dir)
#                         except:
#                             pass
                        
#                     else:
#                         # Compilation failed
#                         st.error("❌ PDF compilation failed")
                        
#                         # Offer LaTeX file
#                         st.download_button(
#                             label="📄 Download LaTeX File",
#                             data=latex_content,
#                             file_name=f"resume_{st.session_state.resume_id}.tex",
#                             mime="text/plain",
#                             use_container_width=True,
#                             key="download_latex_fallback_btn"
#                         )
                
#                 except FileNotFoundError:
#                     st.error("❌ Tectonic not found")
                    
#                     # Offer LaTeX file
#                     st.download_button(
#                         label="📄 Download LaTeX File",
#                         data=latex_content,
#                         file_name=f"resume_{st.session_state.resume_id}.tex",
#                         mime="text/plain",
#                         use_container_width=True,
#                         key="download_latex_tectonic_error_btn"
#                     )
                
#                 except Exception as e:
#                     st.error(f"❌ Error: {str(e)}")
                    
#                     # Always offer LaTeX file
#                     st.download_button(
#                         label="📄 Download LaTeX File",
#                         data=latex_content,
#                         file_name=f"resume_{st.session_state.resume_id}.tex",
#                         mime="text/plain",
#                         use_container_width=True,
#                         key="download_latex_general_error_btn"
#                     )
            
#             except Exception as e:
#                 st.error(f"❌ Error: {str(e)}")

# # Footer
# st.markdown("---")
# st.markdown("*Built with Streamlit • Uses LaTeX for professional formatting*")

# LATESTTTTT


# import streamlit as st

# # set_page_config MUST be the FIRST Streamlit command
# st.set_page_config(
#     page_title="College Resume Builder",
#     page_icon="🎓",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Now import other modules
# import os
# import subprocess
# import uuid
# import re
# from datetime import datetime
# import tempfile
# import shutil

# # Load environment variables
# from dotenv import load_dotenv
# load_dotenv()

# # Now import your utilities
# from utils.latex_generator import fill_latex_template, get_available_templates

# # IMPORTANT: Import AI enhancer safely with try-catch
# try:
#     from utils.ai_enhancer import get_enhancer, enhance_text_with_ai, is_ai_available
#     AI_AVAILABLE = True
# except Exception as e:
#     st.warning(f"⚠️ Note: AI features may be limited. Error: {str(e)[:100]}")
#     AI_AVAILABLE = True  # Still try to use AI, but handle gracefully

# # Custom CSS - This comes AFTER set_page_config
# st.markdown("""
# <style>
#     .main-header {
#         font-size: 2.5rem;
#         color: #1E3A8A;
#         text-align: center;
#         margin-bottom: 1rem;
#     }
#     .sub-header {
#         color: #4B5563;
#         text-align: center;
#         margin-bottom: 2rem;
#     }
#     .stButton button {
#         width: 100%;
#         border-radius: 8px;
#         font-weight: bold;
#     }
#     .stDownloadButton button {
#         background-color: #10B981 !important;
#         color: white !important;
#     }
#     .section-box {
#         padding: 1.5rem;
#         border-radius: 10px;
#         border: 1px solid #E5E7EB;
#         margin-bottom: 1rem;
#         background-color: #F9FAFB;
#     }
#     .ai-badge {
#         background-color: #DBEAFE;
#         color: #1E40AF;
#         padding: 0.2rem 0.5rem;
#         border-radius: 4px;
#         font-size: 0.8rem;
#         font-weight: bold;
#     }
#     .ai-improvement {
#         background-color: #F0F9FF;
#         border-left: 4px solid #3B82F6;
#         padding: 10px;
#         margin: 10px 0;
#         border-radius: 4px;
#     }
#     .warning-box {
#         background-color: #FEF3C7;
#         border-left: 4px solid #F59E0B;
#         padding: 10px;
#         margin: 10px 0;
#         border-radius: 4px;
#     }
# </style>
# """, unsafe_allow_html=True)

# def manual_text_improvement(text):
#     """NO automatic formatting - returns text completely unchanged"""
#     return text

# def safe_enhance_text_with_ai(text, context="", enhancement_type=""):
#     """Safely call AI enhancement with error handling"""
#     try:
#         if AI_AVAILABLE:
#             return enhance_text_with_ai(text, context, enhancement_type)
#     except Exception as e:
#         pass  # Silently return original text
#     return text  # Return ORIGINAL text, no changes

# def apply_ai_enhancement(resume_data, ai_enabled=True):
#     """
#     Apply ONLY AI enhancement to resume sections when explicitly requested
#     NO automatic formatting or changes
#     """
#     if not ai_enabled:
#         return resume_data
    
#     try:
#         # Only apply AI if available
#         if AI_AVAILABLE:
#             enhancer = None
#             try:
#                 enhancer = get_enhancer()
#             except:
#                 pass
            
#             # 1. Enhance summary/objective - ONLY with AI
#             if resume_data['personal']['objective'] and resume_data['personal']['objective'].strip():
#                 if enhancer and hasattr(enhancer, 'is_available') and enhancer.is_available():
#                     try:
#                         enhanced_summary = enhancer.enhance_text(
#                             resume_data['personal']['objective'],
#                             context="Professional resume summary for college student",
#                             enhancement_type="summary"
#                         )
#                         if enhanced_summary and enhanced_summary != resume_data['personal']['objective']:
#                             resume_data['personal']['objective'] = enhanced_summary
#                     except:
#                         pass  # Keep original on error
            
#             # 2. Enhance experience descriptions - ONLY with AI
#             for exp in resume_data['experience']:
#                 if exp.get('description') and exp['description'].strip():
#                     try:
#                         enhanced_desc = enhancer.enhance_text(
#                             exp['description'],
#                             context=f"{exp.get('position', '')} at {exp.get('company', '')}",
#                             enhancement_type="bullet"
#                         )
#                         if enhanced_desc and enhanced_desc != exp['description']:
#                             exp['description'] = enhanced_desc
#                     except:
#                         pass
            
#             # 3. Enhance project descriptions - ONLY with AI
#             for proj in resume_data['projects']:
#                 if proj.get('description') and proj['description'].strip():
#                     try:
#                         enhanced_desc = enhancer.enhance_text(
#                             proj['description'],
#                             context=f"Project: {proj.get('name', '')}",
#                             enhancement_type="bullet"
#                         )
#                         if enhanced_desc and enhanced_desc != proj['description']:
#                             proj['description'] = enhanced_desc
#                     except:
#                         pass
        
#         return resume_data
        
#     except Exception as e:
#         # If AI fails, return original data UNCHANGED
#         return resume_data

# def apply_manual_improvements(resume_data):
#     """NO automatic formatting - returns data completely unchanged"""
#     return resume_data

# # Initialize session state
# def init_session_state():
#     if 'resume_id' not in st.session_state:
#         st.session_state.resume_id = str(uuid.uuid4())[:8]
    
#     # Personal Info
#     if 'personal_info' not in st.session_state:
#         st.session_state.personal_info = {
#             'name': '',
#             'email': '',
#             'phone': '',
#             'linkedin': '',
#             'github': '',
#             'portfolio': '',
#             'objective': ''
#         }
    
#     # Education
#     if 'education' not in st.session_state:
#         st.session_state.education = [{
#             'institution': '',
#             'degree': '',
#             'gpa': '',
#             'years': '',
#             'location': '',
#             'achievements': ''
#         }]
    
#     # Experience
#     if 'experience' not in st.session_state:
#         st.session_state.experience = [{
#             'company': '',
#             'position': '',
#             'years': '',
#             'location': '',
#             'description': ''
#         }]
    
#     # Projects
#     if 'projects' not in st.session_state:
#         st.session_state.projects = [{
#             'name': '',
#             'description': '',
#             'technologies': '',
#             'link': ''
#         }]
    
#     # Skills
#     if 'skills' not in st.session_state:
#         st.session_state.skills = {
#             'programming': '',
#             'frameworks': '',
#             'tools': '',
#             'languages': '',
#             'certifications': ''
#         }
    
#     # Template settings
#     if 'template_settings' not in st.session_state:
#         st.session_state.template_settings = {
#             'template': 'simple',
#             'color': 'blue',
#             'font': 'Arial'
#         }
    
#     # AI settings - ENABLED BY DEFAULT
#     if 'ai_enabled' not in st.session_state:
#         st.session_state.ai_enabled = True
    
#     if 'ai_strength' not in st.session_state:
#         st.session_state.ai_strength = 2

# init_session_state()

# # Title and Header
# st.markdown('<h1 class="main-header">🎓 College Resume Builder</h1>', unsafe_allow_html=True)
# st.markdown('<p class="sub-header">Create professional LaTeX resumes in minutes • AI-powered enhancements</p>', unsafe_allow_html=True)

# # Sidebar
# with st.sidebar:
#     st.image("https://img.icons8.com/color/96/000000/resume.png", width=80)
#     st.markdown("### Resume Settings")
    
#     # Template selection
#     try:
#         templates = get_available_templates()
#         if templates:
#             selected_template = st.selectbox(
#                 "📄 Template Style",
#                 list(templates.keys()),
#                 format_func=lambda x: templates[x]['name'],
#                 index=0,
#                 key="sidebar_template_select"
#             )
#             st.session_state.template_settings['template'] = selected_template
#     except:
#         st.error("Error loading templates")
    
#     # Color scheme
#     colors = {
#         'blue': 'Professional Blue',
#         'navy': 'Deep Navy',
#         'green': 'Forest Green',
#         'purple': 'Royal Purple',
#         'red': 'Crimson Red',
#         'black': 'Classic Black'
#     }
#     selected_color = st.selectbox(
#         "🎨 Color Theme",
#         list(colors.keys()),
#         format_func=lambda x: colors[x],
#         index=0,
#         key="sidebar_color_select"
#     )
#     st.session_state.template_settings['color'] = selected_color
    
#     # Font selection
#     fonts = ['Arial', 'Times New Roman', 'Helvetica', 'Palatino', 'Computer Modern']
#     selected_font = st.selectbox("🔤 Font Family", fonts, index=0, key="sidebar_font_select")
#     st.session_state.template_settings['font'] = selected_font
    
#     st.divider()
    
#     # AI Settings - ENABLED!
#     st.markdown("### 🤖 AI Assistant")
    
#     ai_enabled = st.toggle("Enable AI Features", value=True, help="AI will enhance text ONLY when you click the Enhance button", key="sidebar_ai_toggle")
#     st.session_state.ai_enabled = ai_enabled
    
#     if ai_enabled:
#         st.success("✅ AI enhancement enabled")
        
#         ai_strength = st.select_slider(
#             "AI Enhancement Level",
#             options=[1, 2, 3],
#             value=2,
#             format_func=lambda x: {1: "Light", 2: "Medium", 3: "Strong"}[x],
#             key="sidebar_ai_strength"
#         )
#         st.session_state.ai_strength = ai_strength
        
#         st.caption("💡 Click the ✨ Enhance button to improve text with AI")
#         st.caption("• No automatic formatting")
#         st.caption("• Your text stays exactly as typed")
#         st.caption("• AI only changes what you explicitly enhance")
#     else:
#         st.info("ℹ️ AI enhancement disabled")
    
#     st.divider()
    
#     # Quick Actions
#     st.markdown("### ⚡ Quick Actions")
    
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("🔄 Reset Form", use_container_width=True, key="sidebar_reset_btn"):
#             for key in list(st.session_state.keys()):
#                 if key != 'resume_id':
#                     del st.session_state[key]
#             init_session_state()
#             st.rerun()
    
#     with col2:
#         if st.button("📋 Example Data", use_container_width=True, key="sidebar_example_btn"):
#             # Fill with example data
#             st.session_state.personal_info = {
#                 'name': 'John Doe',
#                 'email': 'john.doe@college.edu',
#                 'phone': '+1 (123) 456-7890',
#                 'linkedin': 'linkedin.com/in/johndoe',
#                 'github': 'github.com/johndoe',
#                 'portfolio': 'johndoe.dev',
#                 'objective': 'Computer Science student with expertise in full-stack development and machine learning. Seeking internship opportunities to apply technical skills in real-world projects.'
#             }
#             st.session_state.education = [{
#                 'institution': 'University of Technology',
#                 'degree': 'B.Tech in Computer Science',
#                 'gpa': '3.8/4.0',
#                 'years': '2021 - 2025',
#                 'location': 'City, State',
#                 'achievements': 'Dean\'s List, Academic Scholarship'
#             }]
#             st.session_state.experience = [{
#                 'company': 'Tech Company Inc.',
#                 'position': 'Software Developer Intern',
#                 'years': 'Jun 2023 - Aug 2023',
#                 'location': 'Remote',
#                 'description': '• Developed web applications using React and Node.js\n• Implemented REST APIs and database schemas\n• Collaborated with team using Git and Agile methodology'
#             }]
#             st.session_state.projects = [{
#                 'name': 'E-commerce Website',
#                 'description': '• Built full-stack e-commerce platform with user authentication\n• Integrated payment gateway and inventory management\n• Deployed on AWS with CI/CD pipeline',
#                 'technologies': 'React, Node.js, MongoDB, AWS',
#                 'link': 'github.com/johndoe/ecommerce'
#             }]
#             st.session_state.skills = {
#                 'programming': 'Python, Java, JavaScript, C++, SQL',
#                 'frameworks': 'React, Node.js, TensorFlow, Django, Spring Boot',
#                 'tools': 'Git, Docker, AWS, VS Code, JIRA',
#                 'languages': 'English (Fluent), Spanish (Intermediate)',
#                 'certifications': 'AWS Certified Developer, Google Data Analytics'
#             }
#             st.rerun()

# # Main Content - Tabs
# tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
#     "👤 Personal", "🎓 Education", "💼 Experience", 
#     "🚀 Projects", "🛠️ Skills", "📄 Generate"
# ])

# # Tab 1: Personal Information
# with tab1:
#     st.markdown("### 👤 Personal Information")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.session_state.personal_info['name'] = st.text_input(
#             "Full Name *",
#             value=st.session_state.personal_info['name'],
#             placeholder="John Doe",
#             key="personal_name"
#         )
        
#         st.session_state.personal_info['email'] = st.text_input(
#             "Email *",
#             value=st.session_state.personal_info['email'],
#             placeholder="john.doe@college.edu",
#             key="personal_email"
#         )
        
#         st.session_state.personal_info['phone'] = st.text_input(
#             "Phone",
#             value=st.session_state.personal_info['phone'],
#             placeholder="+1 (123) 456-7890",
#             key="personal_phone"
#         )
    
#     with col2:
#         st.session_state.personal_info['linkedin'] = st.text_input(
#             "LinkedIn URL",
#             value=st.session_state.personal_info['linkedin'],
#             placeholder="linkedin.com/in/username",
#             key="personal_linkedin"
#         )
        
#         st.session_state.personal_info['github'] = st.text_input(
#             "GitHub URL",
#             value=st.session_state.personal_info['github'],
#             placeholder="github.com/username",
#             key="personal_github"
#         )
        
#         st.session_state.personal_info['portfolio'] = st.text_input(
#             "Portfolio Website",
#             value=st.session_state.personal_info['portfolio'],
#             placeholder="yourportfolio.dev",
#             key="personal_portfolio"
#         )
    
#     # Professional Summary with AI Enhancement
#     st.markdown("### 📝 Professional Summary")
    
#     summary_col1, summary_col2 = st.columns([4, 1])
#     with summary_col1:
#         objective = st.text_area(
#             "Write a brief professional summary (2-3 sentences)",
#             value=st.session_state.personal_info['objective'],
#             height=120,
#             placeholder="Describe your career goals, key skills, and what you're seeking...",
#             key="personal_objective"
#         )
#     with summary_col2:
#         if st.session_state.ai_enabled and objective.strip():
#             if st.button("✨ Enhance", key="personal_enhance_summary", use_container_width=True):
#                 with st.spinner("AI is enhancing..."):
#                     try:
#                         enhanced = safe_enhance_text_with_ai(
#                             objective,
#                             context="Resume summary for college student",
#                             enhancement_type="summary"
#                         )
#                         if enhanced and enhanced != objective:
#                             st.session_state.personal_info['objective'] = enhanced
#                             st.success("Summary enhanced!")
#                             st.rerun()
#                         else:
#                             st.warning("No changes made")
#                     except Exception as e:
#                         st.error(f"AI enhancement failed")
    
#     st.session_state.personal_info['objective'] = objective

# # Tab 2: Education
# with tab2:
#     st.markdown("### 🎓 Education")
    
#     for i, edu in enumerate(st.session_state.education):
#         with st.expander(f"Education {i+1}", expanded=i==0):
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 st.session_state.education[i]['institution'] = st.text_input(
#                     f"Institution {i+1} *",
#                     value=edu['institution'],
#                     key=f"edu_inst_{i}",
#                     placeholder="University Name"
#                 )
                
#                 st.session_state.education[i]['degree'] = st.text_input(
#                     f"Degree {i+1} *",
#                     value=edu['degree'],
#                     key=f"edu_degree_{i}",
#                     placeholder="B.Tech in Computer Science"
#                 )
                
#                 st.session_state.education[i]['gpa'] = st.text_input(
#                     f"GPA {i+1}",
#                     value=edu['gpa'],
#                     key=f"edu_gpa_{i}",
#                     placeholder="3.8/4.0"
#                 )
            
#             with col2:
#                 st.session_state.education[i]['years'] = st.text_input(
#                     f"Years {i+1} *",
#                     value=edu['years'],
#                     key=f"edu_years_{i}",
#                     placeholder="2021 - 2025"
#                 )
                
#                 st.session_state.education[i]['location'] = st.text_input(
#                     f"Location {i+1}",
#                     value=edu['location'],
#                     key=f"edu_location_{i}",
#                     placeholder="City, State"
#                 )
            
#             # Achievements with AI help
#             achievement_col1, achievement_col2 = st.columns([4, 1])
#             with achievement_col1:
#                 achievements = st.text_area(
#                     f"Achievements & Awards {i+1}",
#                     value=edu['achievements'],
#                     key=f"edu_achievements_{i}",
#                     height=80,
#                     placeholder="Dean's List, Scholarships, Honors, etc."
#                 )
#             with achievement_col2:
#                 if st.session_state.ai_enabled and achievements.strip():
#                     if st.button("✨ Enhance", key=f"edu_enhance_achievements_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     achievements,
#                                     context="Academic achievements for resume",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != achievements:
#                                     st.session_state.education[i]['achievements'] = enhanced
#                                     st.success("Achievements enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("No changes made")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.education[i]['achievements'] = achievements
    
#     # Add/Remove Education buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Education", use_container_width=True, key="edu_add_btn"):
#             st.session_state.education.append({
#                 'institution': '',
#                 'degree': '',
#                 'gpa': '',
#                 'years': '',
#                 'location': '',
#                 'achievements': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.education) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="edu_remove_btn"):
#                 st.session_state.education.pop()
#                 st.rerun()

# # Tab 3: Experience
# with tab3:
#     st.markdown("### 💼 Work Experience")
    
#     for i, exp in enumerate(st.session_state.experience):
#         with st.expander(f"Experience {i+1}", expanded=i==0):
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 st.session_state.experience[i]['company'] = st.text_input(
#                     f"Company {i+1} *",
#                     value=exp['company'],
#                     key=f"exp_company_{i}",
#                     placeholder="Company Name"
#                 )
                
#                 st.session_state.experience[i]['position'] = st.text_input(
#                     f"Position {i+1} *",
#                     value=exp['position'],
#                     key=f"exp_position_{i}",
#                     placeholder="Software Developer Intern"
#                 )
            
#             with col2:
#                 st.session_state.experience[i]['years'] = st.text_input(
#                     f"Duration {i+1} *",
#                     value=exp['years'],
#                     key=f"exp_years_{i}",
#                     placeholder="Jun 2023 - Aug 2023"
#                 )
                
#                 st.session_state.experience[i]['location'] = st.text_input(
#                     f"Location {i+1}",
#                     value=exp['location'],
#                     key=f"exp_location_{i}",
#                     placeholder="Remote / City, State"
#                 )
            
#             # Description with AI enhancement
#             desc_col1, desc_col2 = st.columns([4, 1])
#             with desc_col1:
#                 description = st.text_area(
#                     f"Responsibilities & Achievements {i+1} *",
#                     value=exp['description'],
#                     key=f"exp_description_{i}",
#                     height=100,
#                     placeholder="• Developed features using Python and React\n• Optimized database queries improving performance by 30%\n• Collaborated with team using Agile methodology"
#                 )
#             with desc_col2:
#                 if st.session_state.ai_enabled and description.strip():
#                     if st.button("✨ Enhance", key=f"exp_enhance_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     description,
#                                     context=f"{exp['position']} at {exp['company']}",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != description:
#                                     st.session_state.experience[i]['description'] = enhanced
#                                     st.success("Experience enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("No changes made")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.experience[i]['description'] = description
    
#     # Add/Remove Experience buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Experience", use_container_width=True, key="exp_add_btn"):
#             st.session_state.experience.append({
#                 'company': '',
#                 'position': '',
#                 'years': '',
#                 'location': '',
#                 'description': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.experience) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="exp_remove_btn"):
#                 st.session_state.experience.pop()
#                 st.rerun()

# # Tab 4: Projects
# with tab4:
#     st.markdown("### 🚀 Projects")
    
#     for i, proj in enumerate(st.session_state.projects):
#         with st.expander(f"Project {i+1}", expanded=i==0):
#             st.session_state.projects[i]['name'] = st.text_input(
#                 f"Project Name {i+1} *",
#                 value=proj['name'],
#                 key=f"proj_name_{i}",
#                 placeholder="E-commerce Website"
#             )
            
#             # Description with AI enhancement
#             desc_col1, desc_col2 = st.columns([4, 1])
#             with desc_col1:
#                 description = st.text_area(
#                     f"Project Description {i+1} *",
#                     value=proj['description'],
#                     key=f"proj_desc_{i}",
#                     height=100,
#                     placeholder="• Built full-stack e-commerce platform with React and Node.js\n• Implemented user authentication and payment gateway\n• Deployed on AWS with CI/CD pipeline"
#                 )
#             with desc_col2:
#                 if st.session_state.ai_enabled and description.strip():
#                     if st.button("✨ Enhance", key=f"proj_enhance_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     description,
#                                     context=f"Project: {proj['name']}",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != description:
#                                     st.session_state.projects[i]['description'] = enhanced
#                                     st.success("Project description enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("No changes made")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.projects[i]['description'] = description
            
#             col1, col2 = st.columns(2)
#             with col1:
#                 st.session_state.projects[i]['technologies'] = st.text_input(
#                     f"Technologies Used {i+1}",
#                     value=proj['technologies'],
#                     key=f"proj_tech_{i}",
#                     placeholder="React, Node.js, MongoDB, AWS"
#                 )
#             with col2:
#                 st.session_state.projects[i]['link'] = st.text_input(
#                     f"Project Link {i+1}",
#                     value=proj['link'],
#                     key=f"proj_link_{i}",
#                     placeholder="github.com/username/project"
#                 )
    
#     # Add/Remove Project buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Project", use_container_width=True, key="proj_add_btn"):
#             st.session_state.projects.append({
#                 'name': '',
#                 'description': '',
#                 'technologies': '',
#                 'link': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.projects) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="proj_remove_btn"):
#                 st.session_state.projects.pop()
#                 st.rerun()

# # Tab 5: Skills
# with tab5:
#     st.markdown("### 🛠️ Skills & Certifications")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.markdown("#### 💻 Technical Skills")
        
#         programming = st.text_area(
#             "Programming Languages",
#             value=st.session_state.skills['programming'],
#             height=80,
#             placeholder="Python, Java, JavaScript, C++, SQL",
#             key="skills_programming"
#         )
#         st.session_state.skills['programming'] = programming
        
#         frameworks = st.text_area(
#             "Frameworks & Libraries",
#             value=st.session_state.skills['frameworks'],
#             height=80,
#             placeholder="React, Node.js, TensorFlow, Django, Spring Boot",
#             key="skills_frameworks"
#         )
#         st.session_state.skills['frameworks'] = frameworks
        
#         tools = st.text_area(
#             "Tools & Platforms",
#             value=st.session_state.skills['tools'],
#             height=80,
#             placeholder="Git, Docker, AWS, VS Code, JIRA",
#             key="skills_tools"
#         )
#         st.session_state.skills['tools'] = tools
    
#     with col2:
#         st.markdown("#### 📚 Other Skills")
        
#         languages = st.text_area(
#             "Languages",
#             value=st.session_state.skills['languages'],
#             height=80,
#             placeholder="English (Fluent), Spanish (Intermediate), Hindi (Native)",
#             key="skills_languages"
#         )
#         st.session_state.skills['languages'] = languages
        
#         certifications = st.text_area(
#             "Certifications",
#             value=st.session_state.skills['certifications'],
#             height=80,
#             placeholder="AWS Certified Developer, Google Data Analytics, Scrum Master",
#             key="skills_certifications"
#         )
#         st.session_state.skills['certifications'] = certifications
        
#         # AI skill suggestion
#         if st.session_state.ai_enabled:
#             if st.button("💡 Suggest Skills", use_container_width=True, key="skills_suggest_btn"):
#                 education = st.session_state.education[0]['degree'] if st.session_state.education else "Computer Science"
#                 with st.spinner("AI is suggesting skills..."):
#                     try:
#                         if AI_AVAILABLE:
#                             enhancer = get_enhancer()
#                             if enhancer and enhancer.is_available():
#                                 prompt = f"""Suggest ONLY actual skills for a {education} student.
#                                 Return ONLY a comma-separated list of 5-8 relevant skills.
#                                 Format: Skill1, Skill2, Skill3"""
                                
#                                 response = enhancer.model.generate_content(prompt)
#                                 suggested = response.text.strip()
                                
#                                 if suggested:
#                                     st.markdown("#### 🤖 Suggested Skills:")
#                                     st.info(suggested)
                                    
#                                     # Option to apply suggestions
#                                     if st.button("Apply to Programming Skills", key="skills_apply_suggestions_btn"):
#                                         st.session_state.skills['programming'] = suggested
#                                         st.success("Skills applied!")
#                                         st.rerun()
#                     except Exception as e:
#                         st.warning(f"Could not fetch AI suggestions")

# # Tab 6: Generate Resume
# with tab6:
#     st.markdown("### 📄 Generate & Download Resume")
    
#     # Validation
#     required_fields = [
#         (st.session_state.personal_info['name'], "Full Name"),
#         (st.session_state.personal_info['email'], "Email"),
#     ]
    
#     missing_fields = [field for value, field in required_fields if not value.strip()]
    
#     if missing_fields:
#         st.error(f"⚠️ Please fill: {', '.join(missing_fields)}")
    
#     # Show AI status
#     if st.session_state.ai_enabled:
#         ai_status = "✅ AI Enhancement: **ENABLED**"
#         ai_help = "Click the ✨ Enhance button on any section to improve text with AI."
#     else:
#         ai_status = "⚠️ AI Enhancement: **DISABLED**"
#         ai_help = "Enable AI in sidebar for enhancement features."
    
#     st.markdown(f"""
#     <div class="ai-improvement">
#     <strong>{ai_status}</strong><br>
#     <small>{ai_help}</small>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Generate button
#     if st.button("🚀 Generate Resume PDF", type="primary", use_container_width=True, disabled=bool(missing_fields), key="generate_pdf_btn"):
#         with st.spinner("Generating your professional resume..."):
#             try:
#                 # Prepare data
#                 resume_data = {
#                     'personal': {
#                         'name': st.session_state.personal_info.get('name', ''),
#                         'email': st.session_state.personal_info.get('email', ''),
#                         'phone': st.session_state.personal_info.get('phone', ''),
#                         'linkedin': st.session_state.personal_info.get('linkedin', ''),
#                         'github': st.session_state.personal_info.get('github', ''),
#                         'portfolio': st.session_state.personal_info.get('portfolio', ''),
#                         'objective': st.session_state.personal_info.get('objective', '')
#                     },
#                     'education': [],
#                     'experience': [],
#                     'projects': [],
#                     'skills': {
#                         'programming': st.session_state.skills.get('programming', ''),
#                         'frameworks': st.session_state.skills.get('frameworks', ''),
#                         'tools': st.session_state.skills.get('tools', ''),
#                         'languages': st.session_state.skills.get('languages', ''),
#                         'certifications': st.session_state.skills.get('certifications', '')
#                     },
#                     'template': {
#                         'template': st.session_state.template_settings.get('template', 'simple'),
#                         'color': st.session_state.template_settings.get('color', 'blue'),
#                         'font': st.session_state.template_settings.get('font', 'Arial')
#                     },
#                     'metadata': {
#                         'generated_date': datetime.now().strftime("%Y-%m-%d %H:%M"),
#                         'resume_id': st.session_state.resume_id
#                     }
#                 }
                
#                 # Add education entries
#                 for edu in st.session_state.education:
#                     if edu.get('institution') or edu.get('degree'):
#                         resume_data['education'].append({
#                             'institution': edu.get('institution', ''),
#                             'degree': edu.get('degree', ''),
#                             'gpa': edu.get('gpa', ''),
#                             'years': edu.get('years', ''),
#                             'location': edu.get('location', ''),
#                             'achievements': edu.get('achievements', '')
#                         })
                
#                 # Add experience entries
#                 for exp in st.session_state.experience:
#                     if exp.get('company') or exp.get('position'):
#                         resume_data['experience'].append({
#                             'company': exp.get('company', ''),
#                             'position': exp.get('position', ''),
#                             'years': exp.get('years', ''),
#                             'location': exp.get('location', ''),
#                             'description': exp.get('description', '')
#                         })
                
#                 # Add project entries
#                 for proj in st.session_state.projects:
#                     if proj.get('name'):
#                         resume_data['projects'].append({
#                             'name': proj.get('name', ''),
#                             'description': proj.get('description', ''),
#                             'technologies': proj.get('technologies', ''),
#                             'link': proj.get('link', '')
#                         })
                
#                 # NO AUTOMATIC AI ENHANCEMENT DURING GENERATION
#                 # Resume uses EXACTLY what user typed or explicitly enhanced
                
#                 # Generate LaTeX
#                 latex_content = fill_latex_template(resume_data)
                
#                 # Show preview
#                 with st.expander("👁️ LaTeX Preview", expanded=False):
#                     st.code(latex_content[:500] + "..." if len(latex_content) > 500 else latex_content, language="latex")
                
#                 # Create temp directory
#                 temp_dir = tempfile.mkdtemp()
#                 latex_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.tex")
#                 pdf_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.pdf")
                
#                 # Save LaTeX file
#                 with open(latex_file, 'w', encoding='utf-8') as f:
#                     f.write(latex_content)
                
#                 # Try to compile with tectonic
#                 try:
#                     # Check if tectonic exists
#                     try:
#                         subprocess.run(["tectonic", "--version"], capture_output=True, check=True)
#                         tectonic_exists = True
#                     except:
#                         tectonic_exists = False
                    
#                     if not tectonic_exists:
#                         raise FileNotFoundError("Tectonic not found")
                    
#                     st.info("🔄 Compiling LaTeX to PDF...")
                    
#                     # Compile
#                     result = subprocess.run(
#                         ["tectonic", "-X", "compile", latex_file, "--outdir", temp_dir],
#                         capture_output=True,
#                         text=True,
#                         timeout=30
#                     )
                    
#                     if result.returncode == 0 and os.path.exists(pdf_file):
#                         # Read PDF
#                         with open(pdf_file, "rb") as f:
#                             pdf_bytes = f.read()
                        
#                         # Create filename
#                         file_name = f"Resume_{st.session_state.personal_info['name'].replace(' ', '_')}.pdf"
                        
#                         # SUCCESS
#                         st.success("✅ Resume generated successfully!")
                        
#                         # Download button
#                         st.download_button(
#                             label="📥 Download PDF Resume",
#                             data=pdf_bytes,
#                             file_name=file_name,
#                             mime="application/pdf",
#                             use_container_width=True,
#                             type="primary",
#                             key="download_pdf_btn"
#                         )
                        
#                         # Cleanup
#                         try:
#                             shutil.rmtree(temp_dir)
#                         except:
#                             pass
                        
#                     else:
#                         # Compilation failed
#                         st.error("❌ PDF compilation failed")
                        
#                         # Offer LaTeX file
#                         st.download_button(
#                             label="📄 Download LaTeX File",
#                             data=latex_content,
#                             file_name=f"resume_{st.session_state.resume_id}.tex",
#                             mime="text/plain",
#                             use_container_width=True,
#                             key="download_latex_fallback_btn"
#                         )
                
#                 except FileNotFoundError:
#                     st.error("❌ Tectonic not found")
                    
#                     # Offer LaTeX file
#                     st.download_button(
#                         label="📄 Download LaTeX File",
#                         data=latex_content,
#                         file_name=f"resume_{st.session_state.resume_id}.tex",
#                         mime="text/plain",
#                         use_container_width=True,
#                         key="download_latex_tectonic_error_btn"
#                     )
                
#                 except Exception as e:
#                     st.error(f"❌ Error: {str(e)}")
                    
#                     # Always offer LaTeX file
#                     st.download_button(
#                         label="📄 Download LaTeX File",
#                         data=latex_content,
#                         file_name=f"resume_{st.session_state.resume_id}.tex",
#                         mime="text/plain",
#                         use_container_width=True,
#                         key="download_latex_general_error_btn"
#                     )
            
#             except Exception as e:
#                 st.error(f"❌ Error: {str(e)}")

# # Footer
# st.markdown("---")
# st.markdown("*Built with Streamlit • Uses LaTeX for professional formatting*")



# with everything working
# import streamlit as st

# # set_page_config MUST be the FIRST Streamlit command
# st.set_page_config(
#     page_title="College Resume Builder",
#     page_icon="🎓",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Now import other modules
# import os
# import subprocess
# import uuid
# import re
# from datetime import datetime
# import tempfile
# import shutil

# # Load environment variables
# from dotenv import load_dotenv
# load_dotenv()

# # Now import your utilities
# from utils.latex_generator import fill_latex_template, get_available_templates

# # IMPORTANT: Import AI enhancer safely with try-catch
# try:
#     from utils.ai_enhancer import get_enhancer, enhance_text_with_ai, is_ai_available
#     AI_AVAILABLE = True
# except Exception as e:
#     st.warning(f"⚠️ Note: AI features may be limited. Error: {str(e)[:100]}")
#     AI_AVAILABLE = True  # Still try to use AI, but handle gracefully

# # Custom CSS - This comes AFTER set_page_config
# st.markdown("""
# <style>
#     .main-header {
#         font-size: 2.5rem;
#         color: #1E3A8A;
#         text-align: center;
#         margin-bottom: 1rem;
#     }
#     .sub-header {
#         color: #4B5563;
#         text-align: center;
#         margin-bottom: 2rem;
#     }
#     .stButton button {
#         width: 100%;
#         border-radius: 8px;
#         font-weight: bold;
#     }
#     .stDownloadButton button {
#         background-color: #10B981 !important;
#         color: white !important;
#     }
#     .section-box {
#         padding: 1.5rem;
#         border-radius: 10px;
#         border: 1px solid #E5E7EB;
#         margin-bottom: 1rem;
#         background-color: #F9FAFB;
#     }
#     .ai-badge {
#         background-color: #DBEAFE;
#         color: #1E40AF;
#         padding: 0.2rem 0.5rem;
#         border-radius: 4px;
#         font-size: 0.8rem;
#         font-weight: bold;
#     }
#     .ai-improvement {
#         background-color: #F0F9FF;
#         border-left: 4px solid #3B82F6;
#         padding: 10px;
#         margin: 10px 0;
#         border-radius: 4px;
#     }
#     .warning-box {
#         background-color: #FEF3C7;
#         border-left: 4px solid #F59E0B;
#         padding: 10px;
#         margin: 10px 0;
#         border-radius: 4px;
#     }
# </style>
# """, unsafe_allow_html=True)

# def safe_enhance_text_with_ai(text, context="", enhancement_type=""):
#     """ONLY use AI enhancement - no manual fallback"""
#     try:
#         if AI_AVAILABLE:
#             # Direct call to AI enhancement
#             enhanced = enhance_text_with_ai(text, context, enhancement_type)
#             # Only return if AI actually changed something
#             if enhanced and enhanced != text:
#                 return enhanced
#     except Exception as e:
#         # If AI fails, return original text UNCHANGED
#         pass
#     # Return original text if AI didn't change it or failed
#     return text

# # Initialize session state
# def init_session_state():
#     if 'resume_id' not in st.session_state:
#         st.session_state.resume_id = str(uuid.uuid4())[:8]
    
#     # Personal Info
#     if 'personal_info' not in st.session_state:
#         st.session_state.personal_info = {
#             'name': '',
#             'email': '',
#             'phone': '',
#             'linkedin': '',
#             'github': '',
#             'portfolio': '',
#             'objective': ''
#         }
    
#     # Education
#     if 'education' not in st.session_state:
#         st.session_state.education = [{
#             'institution': '',
#             'degree': '',
#             'gpa': '',
#             'years': '',
#             'location': '',
#             'achievements': ''
#         }]
    
#     # Experience
#     if 'experience' not in st.session_state:
#         st.session_state.experience = [{
#             'company': '',
#             'position': '',
#             'years': '',
#             'location': '',
#             'description': ''
#         }]
    
#     # Projects
#     if 'projects' not in st.session_state:
#         st.session_state.projects = [{
#             'name': '',
#             'description': '',
#             'technologies': '',
#             'link': ''
#         }]
    
#     # Skills
#     if 'skills' not in st.session_state:
#         st.session_state.skills = {
#             'programming': '',
#             'frameworks': '',
#             'tools': '',
#             'languages': '',
#             'certifications': ''
#         }
    
#     # Template settings
#     if 'template_settings' not in st.session_state:
#         st.session_state.template_settings = {
#             'template': 'simple',
#             'color': 'blue',
#             'font': 'Arial'
#         }
    
#     # AI settings - ENABLED BY DEFAULT
#     if 'ai_enabled' not in st.session_state:
#         st.session_state.ai_enabled = True
    
#     if 'ai_strength' not in st.session_state:
#         st.session_state.ai_strength = 2

# init_session_state()

# # Title and Header
# st.markdown('<h1 class="main-header">🎓 College Resume Builder</h1>', unsafe_allow_html=True)
# st.markdown('<p class="sub-header">Create professional LaTeX resumes in minutes • AI-powered enhancements</p>', unsafe_allow_html=True)

# # Sidebar
# with st.sidebar:
#     st.image("https://img.icons8.com/color/96/000000/resume.png", width=80)
#     st.markdown("### Resume Settings")
    
#     # Template selection
#     try:
#         templates = get_available_templates()
#         if templates:
#             selected_template = st.selectbox(
#                 "📄 Template Style",
#                 list(templates.keys()),
#                 format_func=lambda x: templates[x]['name'],
#                 index=0,
#                 key="sidebar_template_select"
#             )
#             st.session_state.template_settings['template'] = selected_template
#     except:
#         st.error("Error loading templates")
    
#     # Color scheme
#     colors = {
#         'blue': 'Professional Blue',
#         'navy': 'Deep Navy',
#         'green': 'Forest Green',
#         'purple': 'Royal Purple',
#         'red': 'Crimson Red',
#         'black': 'Classic Black'
#     }
#     selected_color = st.selectbox(
#         "🎨 Color Theme",
#         list(colors.keys()),
#         format_func=lambda x: colors[x],
#         index=0,
#         key="sidebar_color_select"
#     )
#     st.session_state.template_settings['color'] = selected_color
    
#     # Font selection
#     fonts = ['Arial', 'Times New Roman', 'Helvetica', 'Palatino', 'Computer Modern']
#     selected_font = st.selectbox("🔤 Font Family", fonts, index=0, key="sidebar_font_select")
#     st.session_state.template_settings['font'] = selected_font
    
#     st.divider()
    
#     # AI Settings - ENABLED!
#     st.markdown("### 🤖 AI Assistant")
    
#     ai_enabled = st.toggle("Enable AI Features", value=True, help="AI will enhance text when you click the Enhance button", key="sidebar_ai_toggle")
#     st.session_state.ai_enabled = ai_enabled
    
#     if ai_enabled:
#         st.success("✅ AI enhancement enabled")
        
#         ai_strength = st.select_slider(
#             "AI Enhancement Level",
#             options=[1, 2, 3],
#             value=2,
#             format_func=lambda x: {1: "Light", 2: "Medium", 3: "Strong"}[x],
#             key="sidebar_ai_strength"
#         )
#         st.session_state.ai_strength = ai_strength
        
#         st.caption("💡 Click the ✨ Enhance button to improve text with AI")
#         st.caption("• AI only changes what you explicitly enhance")
#         st.caption("• No automatic formatting")
#         st.caption("• Your text stays exactly as typed unless enhanced")
#     else:
#         st.info("ℹ️ AI enhancement disabled")
    
#     st.divider()
    
#     # Quick Actions
#     st.markdown("### ⚡ Quick Actions")
    
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("🔄 Reset Form", use_container_width=True, key="sidebar_reset_btn"):
#             for key in list(st.session_state.keys()):
#                 if key != 'resume_id':
#                     del st.session_state[key]
#             init_session_state()
#             st.rerun()
    
#     with col2:
#         if st.button("📋 Example Data", use_container_width=True, key="sidebar_example_btn"):
#             # Fill with example data
#             st.session_state.personal_info = {
#                 'name': 'John Doe',
#                 'email': 'john.doe@college.edu',
#                 'phone': '+1 (123) 456-7890',
#                 'linkedin': 'linkedin.com/in/johndoe',
#                 'github': 'github.com/johndoe',
#                 'portfolio': 'johndoe.dev',
#                 'objective': 'Computer Science student with expertise in full-stack development and machine learning. Seeking internship opportunities to apply technical skills in real-world projects.'
#             }
#             st.session_state.education = [{
#                 'institution': 'University of Technology',
#                 'degree': 'B.Tech in Computer Science',
#                 'gpa': '3.8/4.0',
#                 'years': '2021 - 2025',
#                 'location': 'City, State',
#                 'achievements': 'Dean\'s List, Academic Scholarship'
#             }]
#             st.session_state.experience = [{
#                 'company': 'Tech Company Inc.',
#                 'position': 'Software Developer Intern',
#                 'years': 'Jun 2023 - Aug 2023',
#                 'location': 'Remote',
#                 'description': '• Developed web applications using React and Node.js\n• Implemented REST APIs and database schemas\n• Collaborated with team using Git and Agile methodology'
#             }]
#             st.session_state.projects = [{
#                 'name': 'E-commerce Website',
#                 'description': '• Built full-stack e-commerce platform with user authentication\n• Integrated payment gateway and inventory management\n• Deployed on AWS with CI/CD pipeline',
#                 'technologies': 'React, Node.js, MongoDB, AWS',
#                 'link': 'github.com/johndoe/ecommerce'
#             }]
#             st.session_state.skills = {
#                 'programming': 'Python, Java, JavaScript, C++, SQL',
#                 'frameworks': 'React, Node.js, TensorFlow, Django, Spring Boot',
#                 'tools': 'Git, Docker, AWS, VS Code, JIRA',
#                 'languages': 'English (Fluent), Spanish (Intermediate)',
#                 'certifications': 'AWS Certified Developer, Google Data Analytics'
#             }
#             st.rerun()

# # Main Content - Tabs
# tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
#     "👤 Personal", "🎓 Education", "💼 Experience", 
#     "🚀 Projects", "🛠️ Skills", "📄 Generate"
# ])

# # Tab 1: Personal Information
# with tab1:
#     st.markdown("### 👤 Personal Information")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.session_state.personal_info['name'] = st.text_input(
#             "Full Name *",
#             value=st.session_state.personal_info['name'],
#             placeholder="John Doe",
#             key="personal_name"
#         )
        
#         st.session_state.personal_info['email'] = st.text_input(
#             "Email *",
#             value=st.session_state.personal_info['email'],
#             placeholder="john.doe@college.edu",
#             key="personal_email"
#         )
        
#         st.session_state.personal_info['phone'] = st.text_input(
#             "Phone",
#             value=st.session_state.personal_info['phone'],
#             placeholder="+1 (123) 456-7890",
#             key="personal_phone"
#         )
    
#     with col2:
#         st.session_state.personal_info['linkedin'] = st.text_input(
#             "LinkedIn URL",
#             value=st.session_state.personal_info['linkedin'],
#             placeholder="linkedin.com/in/username",
#             key="personal_linkedin"
#         )
        
#         st.session_state.personal_info['github'] = st.text_input(
#             "GitHub URL",
#             value=st.session_state.personal_info['github'],
#             placeholder="github.com/username",
#             key="personal_github"
#         )
        
#         st.session_state.personal_info['portfolio'] = st.text_input(
#             "Portfolio Website",
#             value=st.session_state.personal_info['portfolio'],
#             placeholder="yourportfolio.dev",
#             key="personal_portfolio"
#         )
    
#     # Professional Summary with AI Enhancement
#     st.markdown("### 📝 Professional Summary")
    
#     summary_col1, summary_col2 = st.columns([4, 1])
#     with summary_col1:
#         objective = st.text_area(
#             "Write a brief professional summary (2-3 sentences)",
#             value=st.session_state.personal_info['objective'],
#             height=120,
#             placeholder="Describe your career goals, key skills, and what you're seeking...",
#             key="personal_objective"
#         )
#     with summary_col2:
#         if st.session_state.ai_enabled and objective.strip():
#             if st.button("✨ Enhance", key="personal_enhance_summary", use_container_width=True):
#                 with st.spinner("AI is enhancing..."):
#                     try:
#                         enhanced = safe_enhance_text_with_ai(
#                             objective,
#                             context="Resume summary for college student",
#                             enhancement_type="summary"
#                         )
#                         if enhanced and enhanced != objective:
#                             st.session_state.personal_info['objective'] = enhanced
#                             st.success("Summary enhanced!")
#                             st.rerun()
#                         else:
#                             st.warning("AI didn't change the text")
#                     except Exception as e:
#                         st.error(f"AI enhancement failed: {str(e)}")
    
#     st.session_state.personal_info['objective'] = objective

# # Tab 2: Education
# with tab2:
#     st.markdown("### 🎓 Education")
    
#     for i, edu in enumerate(st.session_state.education):
#         with st.expander(f"Education {i+1}", expanded=i==0):
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 st.session_state.education[i]['institution'] = st.text_input(
#                     f"Institution {i+1} *",
#                     value=edu['institution'],
#                     key=f"edu_inst_{i}",
#                     placeholder="University Name"
#                 )
                
#                 st.session_state.education[i]['degree'] = st.text_input(
#                     f"Degree {i+1} *",
#                     value=edu['degree'],
#                     key=f"edu_degree_{i}",
#                     placeholder="B.Tech in Computer Science"
#                 )
                
#                 st.session_state.education[i]['gpa'] = st.text_input(
#                     f"GPA {i+1}",
#                     value=edu['gpa'],
#                     key=f"edu_gpa_{i}",
#                     placeholder="3.8/4.0"
#                 )
            
#             with col2:
#                 st.session_state.education[i]['years'] = st.text_input(
#                     f"Years {i+1} *",
#                     value=edu['years'],
#                     key=f"edu_years_{i}",
#                     placeholder="2021 - 2025"
#                 )
                
#                 st.session_state.education[i]['location'] = st.text_input(
#                     f"Location {i+1}",
#                     value=edu['location'],
#                     key=f"edu_location_{i}",
#                     placeholder="City, State"
#                 )
            
#             # Achievements with AI help
#             achievement_col1, achievement_col2 = st.columns([4, 1])
#             with achievement_col1:
#                 achievements = st.text_area(
#                     f"Achievements & Awards {i+1}",
#                     value=edu['achievements'],
#                     key=f"edu_achievements_{i}",
#                     height=80,
#                     placeholder="Dean's List, Scholarships, Honors, etc."
#                 )
#             with achievement_col2:
#                 if st.session_state.ai_enabled and achievements.strip():
#                     if st.button("✨ Enhance", key=f"edu_enhance_achievements_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     achievements,
#                                     context="Academic achievements for resume",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != achievements:
#                                     st.session_state.education[i]['achievements'] = enhanced
#                                     st.success("Achievements enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("AI didn't change the text")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.education[i]['achievements'] = achievements
    
#     # Add/Remove Education buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Education", use_container_width=True, key="edu_add_btn"):
#             st.session_state.education.append({
#                 'institution': '',
#                 'degree': '',
#                 'gpa': '',
#                 'years': '',
#                 'location': '',
#                 'achievements': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.education) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="edu_remove_btn"):
#                 st.session_state.education.pop()
#                 st.rerun()

# # Tab 3: Experience
# with tab3:
#     st.markdown("### 💼 Work Experience")
    
#     for i, exp in enumerate(st.session_state.experience):
#         with st.expander(f"Experience {i+1}", expanded=i==0):
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 st.session_state.experience[i]['company'] = st.text_input(
#                     f"Company {i+1} *",
#                     value=exp['company'],
#                     key=f"exp_company_{i}",
#                     placeholder="Company Name"
#                 )
                
#                 st.session_state.experience[i]['position'] = st.text_input(
#                     f"Position {i+1} *",
#                     value=exp['position'],
#                     key=f"exp_position_{i}",
#                     placeholder="Software Developer Intern"
#                 )
            
#             with col2:
#                 st.session_state.experience[i]['years'] = st.text_input(
#                     f"Duration {i+1} *",
#                     value=exp['years'],
#                     key=f"exp_years_{i}",
#                     placeholder="Jun 2023 - Aug 2023"
#                 )
                
#                 st.session_state.experience[i]['location'] = st.text_input(
#                     f"Location {i+1}",
#                     value=exp['location'],
#                     key=f"exp_location_{i}",
#                     placeholder="Remote / City, State"
#                 )
            
#             # Description with AI enhancement
#             desc_col1, desc_col2 = st.columns([4, 1])
#             with desc_col1:
#                 description = st.text_area(
#                     f"Responsibilities & Achievements {i+1} *",
#                     value=exp['description'],
#                     key=f"exp_description_{i}",
#                     height=100,
#                     placeholder="• Developed features using Python and React\n• Optimized database queries improving performance by 30%\n• Collaborated with team using Agile methodology"
#                 )
#             with desc_col2:
#                 if st.session_state.ai_enabled and description.strip():
#                     if st.button("✨ Enhance", key=f"exp_enhance_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     description,
#                                     context=f"{exp['position']} at {exp['company']}",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != description:
#                                     st.session_state.experience[i]['description'] = enhanced
#                                     st.success("Experience enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("AI didn't change the text")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.experience[i]['description'] = description
    
#     # Add/Remove Experience buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Experience", use_container_width=True, key="exp_add_btn"):
#             st.session_state.experience.append({
#                 'company': '',
#                 'position': '',
#                 'years': '',
#                 'location': '',
#                 'description': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.experience) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="exp_remove_btn"):
#                 st.session_state.experience.pop()
#                 st.rerun()

# # Tab 4: Projects
# with tab4:
#     st.markdown("### 🚀 Projects")
    
#     for i, proj in enumerate(st.session_state.projects):
#         with st.expander(f"Project {i+1}", expanded=i==0):
#             st.session_state.projects[i]['name'] = st.text_input(
#                 f"Project Name {i+1} *",
#                 value=proj['name'],
#                 key=f"proj_name_{i}",
#                 placeholder="E-commerce Website"
#             )
            
#             # Description with AI enhancement
#             desc_col1, desc_col2 = st.columns([4, 1])
#             with desc_col1:
#                 description = st.text_area(
#                     f"Project Description {i+1} *",
#                     value=proj['description'],
#                     key=f"proj_desc_{i}",
#                     height=100,
#                     placeholder="• Built full-stack e-commerce platform with React and Node.js\n• Implemented user authentication and payment gateway\n• Deployed on AWS with CI/CD pipeline"
#                 )
#             with desc_col2:
#                 if st.session_state.ai_enabled and description.strip():
#                     if st.button("✨ Enhance", key=f"proj_enhance_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     description,
#                                     context=f"Project: {proj['name']}",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != description:
#                                     st.session_state.projects[i]['description'] = enhanced
#                                     st.success("Project description enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("AI didn't change the text")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.projects[i]['description'] = description
            
#             col1, col2 = st.columns(2)
#             with col1:
#                 st.session_state.projects[i]['technologies'] = st.text_input(
#                     f"Technologies Used {i+1}",
#                     value=proj['technologies'],
#                     key=f"proj_tech_{i}",
#                     placeholder="React, Node.js, MongoDB, AWS"
#                 )
#             with col2:
#                 st.session_state.projects[i]['link'] = st.text_input(
#                     f"Project Link {i+1}",
#                     value=proj['link'],
#                     key=f"proj_link_{i}",
#                     placeholder="github.com/username/project"
#                 )
    
#     # Add/Remove Project buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Project", use_container_width=True, key="proj_add_btn"):
#             st.session_state.projects.append({
#                 'name': '',
#                 'description': '',
#                 'technologies': '',
#                 'link': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.projects) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="proj_remove_btn"):
#                 st.session_state.projects.pop()
#                 st.rerun()

# # Tab 5: Skills
# with tab5:
#     st.markdown("### 🛠️ Skills & Certifications")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.markdown("#### 💻 Technical Skills")
        
#         programming = st.text_area(
#             "Programming Languages",
#             value=st.session_state.skills['programming'],
#             height=80,
#             placeholder="Python, Java, JavaScript, C++, SQL",
#             key="skills_programming"
#         )
#         st.session_state.skills['programming'] = programming
        
#         frameworks = st.text_area(
#             "Frameworks & Libraries",
#             value=st.session_state.skills['frameworks'],
#             height=80,
#             placeholder="React, Node.js, TensorFlow, Django, Spring Boot",
#             key="skills_frameworks"
#         )
#         st.session_state.skills['frameworks'] = frameworks
        
#         tools = st.text_area(
#             "Tools & Platforms",
#             value=st.session_state.skills['tools'],
#             height=80,
#             placeholder="Git, Docker, AWS, VS Code, JIRA",
#             key="skills_tools"
#         )
#         st.session_state.skills['tools'] = tools
    
#     with col2:
#         st.markdown("#### 📚 Other Skills")
        
#         languages = st.text_area(
#             "Languages",
#             value=st.session_state.skills['languages'],
#             height=80,
#             placeholder="English (Fluent), Spanish (Intermediate), Hindi (Native)",
#             key="skills_languages"
#         )
#         st.session_state.skills['languages'] = languages
        
#         certifications = st.text_area(
#             "Certifications",
#             value=st.session_state.skills['certifications'],
#             height=80,
#             placeholder="AWS Certified Developer, Google Data Analytics, Scrum Master",
#             key="skills_certifications"
#         )
#         st.session_state.skills['certifications'] = certifications
        
#         # AI skill suggestion
#         if st.session_state.ai_enabled:
#             if st.button("💡 Suggest Skills", use_container_width=True, key="skills_suggest_btn"):
#                 education = st.session_state.education[0]['degree'] if st.session_state.education else "Computer Science"
#                 with st.spinner("AI is suggesting skills..."):
#                     try:
#                         if AI_AVAILABLE:
#                             enhancer = get_enhancer()
#                             if enhancer and enhancer.is_available():
#                                 prompt = f"""Suggest ONLY actual skills for a {education} student.
#                                 Return ONLY a comma-separated list of 5-8 relevant skills.
#                                 Format: Skill1, Skill2, Skill3"""
                                
#                                 response = enhancer.model.generate_content(prompt)
#                                 suggested = response.text.strip()
                                
#                                 if suggested:
#                                     st.markdown("#### 🤖 Suggested Skills:")
#                                     st.info(suggested)
                                    
#                                     # Option to apply suggestions
#                                     if st.button("Apply to Programming Skills", key="skills_apply_suggestions_btn"):
#                                         st.session_state.skills['programming'] = suggested
#                                         st.success("Skills applied!")
#                                         st.rerun()
#                     except Exception as e:
#                         st.warning(f"Could not fetch AI suggestions")

# # Tab 6: Generate Resume
# with tab6:
#     st.markdown("### 📄 Generate & Download Resume")
    
#     # Validation
#     required_fields = [
#         (st.session_state.personal_info['name'], "Full Name"),
#         (st.session_state.personal_info['email'], "Email"),
#     ]
    
#     missing_fields = [field for value, field in required_fields if not value.strip()]
    
#     if missing_fields:
#         st.error(f"⚠️ Please fill: {', '.join(missing_fields)}")
    
#     # Show AI status
#     if st.session_state.ai_enabled:
#         ai_status = "✅ AI Enhancement: **ENABLED**"
#         ai_help = "Click the ✨ Enhance button on any section to improve text with AI."
#     else:
#         ai_status = "⚠️ AI Enhancement: **DISABLED**"
#         ai_help = "Enable AI in sidebar for enhancement features."
    
#     st.markdown(f"""
#     <div class="ai-improvement">
#     <strong>{ai_status}</strong><br>
#     <small>{ai_help}</small>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Generate button
#     if st.button("🚀 Generate Resume PDF", type="primary", use_container_width=True, disabled=bool(missing_fields), key="generate_pdf_btn"):
#         with st.spinner("Generating your professional resume..."):
#             try:
#                 # Prepare data
#                 resume_data = {
#                     'personal': {
#                         'name': st.session_state.personal_info.get('name', ''),
#                         'email': st.session_state.personal_info.get('email', ''),
#                         'phone': st.session_state.personal_info.get('phone', ''),
#                         'linkedin': st.session_state.personal_info.get('linkedin', ''),
#                         'github': st.session_state.personal_info.get('github', ''),
#                         'portfolio': st.session_state.personal_info.get('portfolio', ''),
#                         'objective': st.session_state.personal_info.get('objective', '')
#                     },
#                     'education': [],
#                     'experience': [],
#                     'projects': [],
#                     'skills': {
#                         'programming': st.session_state.skills.get('programming', ''),
#                         'frameworks': st.session_state.skills.get('frameworks', ''),
#                         'tools': st.session_state.skills.get('tools', ''),
#                         'languages': st.session_state.skills.get('languages', ''),
#                         'certifications': st.session_state.skills.get('certifications', '')
#                     },
#                     'template': {
#                         'template': st.session_state.template_settings.get('template', 'simple'),
#                         'color': st.session_state.template_settings.get('color', 'blue'),
#                         'font': st.session_state.template_settings.get('font', 'Arial')
#                     },
#                     'metadata': {
#                         'generated_date': datetime.now().strftime("%Y-%m-%d %H:%M"),
#                         'resume_id': st.session_state.resume_id
#                     }
#                 }
                
#                 # Add education entries
#                 for edu in st.session_state.education:
#                     if edu.get('institution') or edu.get('degree'):
#                         resume_data['education'].append({
#                             'institution': edu.get('institution', ''),
#                             'degree': edu.get('degree', ''),
#                             'gpa': edu.get('gpa', ''),
#                             'years': edu.get('years', ''),
#                             'location': edu.get('location', ''),
#                             'achievements': edu.get('achievements', '')
#                         })
                
#                 # Add experience entries
#                 for exp in st.session_state.experience:
#                     if exp.get('company') or exp.get('position'):
#                         resume_data['experience'].append({
#                             'company': exp.get('company', ''),
#                             'position': exp.get('position', ''),
#                             'years': exp.get('years', ''),
#                             'location': exp.get('location', ''),
#                             'description': exp.get('description', '')
#                         })
                
#                 # Add project entries
#                 for proj in st.session_state.projects:
#                     if proj.get('name'):
#                         resume_data['projects'].append({
#                             'name': proj.get('name', ''),
#                             'description': proj.get('description', ''),
#                             'technologies': proj.get('technologies', ''),
#                             'link': proj.get('link', '')
#                         })
                
#                 # NO AUTOMATIC AI ENHANCEMENT DURING GENERATION
#                 # Resume uses EXACTLY what user typed or explicitly enhanced
                
#                 # Generate LaTeX
#                 latex_content = fill_latex_template(resume_data)
                
#                 # Show preview
#                 with st.expander("👁️ LaTeX Preview", expanded=False):
#                     st.code(latex_content[:500] + "..." if len(latex_content) > 500 else latex_content, language="latex")
                
#                 # Create temp directory
#                 temp_dir = tempfile.mkdtemp()
#                 latex_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.tex")
#                 pdf_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.pdf")
                
#                 # Save LaTeX file
#                 with open(latex_file, 'w', encoding='utf-8') as f:
#                     f.write(latex_content)
                
#                 # Try to compile with tectonic
#                 try:
#                     # Check if tectonic exists
#                     try:
#                         subprocess.run(["tectonic", "--version"], capture_output=True, check=True)
#                         tectonic_exists = True
#                     except:
#                         tectonic_exists = False
                    
#                     if not tectonic_exists:
#                         raise FileNotFoundError("Tectonic not found")
                    
#                     st.info("🔄 Compiling LaTeX to PDF...")
                    
#                     # Compile
#                     result = subprocess.run(
#                         ["tectonic", "-X", "compile", latex_file, "--outdir", temp_dir],
#                         capture_output=True,
#                         text=True,
#                         timeout=30
#                     )
                    
#                     if result.returncode == 0 and os.path.exists(pdf_file):
#                         # Read PDF
#                         with open(pdf_file, "rb") as f:
#                             pdf_bytes = f.read()
                        
#                         # Create filename
#                         file_name = f"Resume_{st.session_state.personal_info['name'].replace(' ', '_')}.pdf"
                        
#                         # SUCCESS
#                         st.success("✅ Resume generated successfully!")
                        
#                         # Download button
#                         st.download_button(
#                             label="📥 Download PDF Resume",
#                             data=pdf_bytes,
#                             file_name=file_name,
#                             mime="application/pdf",
#                             use_container_width=True,
#                             type="primary",
#                             key="download_pdf_btn"
#                         )
                        
#                         # Cleanup
#                         try:
#                             shutil.rmtree(temp_dir)
#                         except:
#                             pass
                        
#                     else:
#                         # Compilation failed
#                         st.error("❌ PDF compilation failed")
                        
#                         # Offer LaTeX file
#                         st.download_button(
#                             label="📄 Download LaTeX File",
#                             data=latex_content,
#                             file_name=f"resume_{st.session_state.resume_id}.tex",
#                             mime="text/plain",
#                             use_container_width=True,
#                             key="download_latex_fallback_btn"
#                         )
                
#                 except FileNotFoundError:
#                     st.error("❌ Tectonic not found")
                    
#                     # Offer LaTeX file
#                     st.download_button(
#                         label="📄 Download LaTeX File",
#                         data=latex_content,
#                         file_name=f"resume_{st.session_state.resume_id}.tex",
#                         mime="text/plain",
#                         use_container_width=True,
#                         key="download_latex_tectonic_error_btn"
#                     )
                
#                 except Exception as e:
#                     st.error(f"❌ Error: {str(e)}")
                    
#                     # Always offer LaTeX file
#                     st.download_button(
#                         label="📄 Download LaTeX File",
#                         data=latex_content,
#                         file_name=f"resume_{st.session_state.resume_id}.tex",
#                         mime="text/plain",
#                         use_container_width=True,
#                         key="download_latex_general_error_btn"
#                     )
            
#             except Exception as e:
#                 st.error(f"❌ Error: {str(e)}")

# # Footer
# st.markdown("---")
# st.markdown("*Built with Streamlit • Uses LaTeX for professional formatting*")

# import streamlit as st

# # set_page_config MUST be the FIRST Streamlit command
# st.set_page_config(
#     page_title="College Resume Builder",
#     page_icon="🎓",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # Now import other modules
# import os
# import subprocess
# import uuid
# import re
# from datetime import datetime
# import tempfile
# import shutil

# # Load environment variables
# from dotenv import load_dotenv
# load_dotenv()

# # Now import your utilities
# from utils.latex_generator import fill_latex_template, get_available_templates

# # IMPORTANT: Import AI enhancer safely with try-catch
# try:
#     from utils.ai_enhancer import get_enhancer, enhance_text_with_ai, is_ai_available
#     AI_AVAILABLE = True
# except Exception as e:
#     st.warning(f"⚠️ Note: AI features may be limited. Error: {str(e)[:100]}")
#     AI_AVAILABLE = True  # Still try to use AI, but handle gracefully

# # Custom CSS - This comes AFTER set_page_config
# st.markdown("""
# <style>
#     .main-header {
#         font-size: 2.5rem;
#         color: #1E3A8A;
#         text-align: center;
#         margin-bottom: 1rem;
#     }
#     .sub-header {
#         color: #4B5563;
#         text-align: center;
#         margin-bottom: 2rem;
#     }
#     .stButton button {
#         width: 100%;
#         border-radius: 8px;
#         font-weight: bold;
#     }
#     .stDownloadButton button {
#         background-color: #10B981 !important;
#         color: white !important;
#     }
#     .section-box {
#         padding: 1.5rem;
#         border-radius: 10px;
#         border: 1px solid #E5E7EB;
#         margin-bottom: 1rem;
#         background-color: #F9FAFB;
#     }
#     .ai-badge {
#         background-color: #DBEAFE;
#         color: #1E40AF;
#         padding: 0.2rem 0.5rem;
#         border-radius: 4px;
#         font-size: 0.8rem;
#         font-weight: bold;
#     }
#     .ai-improvement {
#         background-color: #F0F9FF;
#         border-left: 4px solid #3B82F6;
#         padding: 10px;
#         margin: 10px 0;
#         border-radius: 4px;
#     }
#     .warning-box {
#         background-color: #FEF3C7;
#         border-left: 4px solid #F59E0B;
#         padding: 10px;
#         margin: 10px 0;
#         border-radius: 4px;
#     }
# </style>
# """, unsafe_allow_html=True)

# def safe_enhance_text_with_ai(text, context="", enhancement_type=""):
#     """ONLY use AI enhancement - no manual fallback"""
#     try:
#         if AI_AVAILABLE:
#             # Direct call to AI enhancement
#             enhanced = enhance_text_with_ai(text, context, enhancement_type)
#             # Only return if AI actually changed something
#             if enhanced and enhanced != text:
#                 return enhanced
#     except Exception as e:
#         # If AI fails, return original text UNCHANGED
#         pass
#     # Return original text if AI didn't change it or failed
#     return text

# # Initialize session state
# def init_session_state():
#     if 'resume_id' not in st.session_state:
#         st.session_state.resume_id = str(uuid.uuid4())[:8]
    
#     # Personal Info - UPDATED with LeetCode
#     if 'personal_info' not in st.session_state:
#         st.session_state.personal_info = {
#             'name': '',
#             'email': '',
#             'phone': '',
#             'linkedin': '',
#             'github': '',
#             'leetcode': '',  # Added LeetCode
#             'portfolio': '',
#             'objective': ''
#         }
    
#     # Education
#     if 'education' not in st.session_state:
#         st.session_state.education = [{
#             'institution': '',
#             'degree': '',
#             'gpa': '',
#             'years': '',
#             'location': '',
#             'achievements': ''
#         }]
    
#     # Experience
#     if 'experience' not in st.session_state:
#         st.session_state.experience = [{
#             'company': '',
#             'position': '',
#             'years': '',
#             'location': '',
#             'description': ''
#         }]
    
#     # Projects
#     if 'projects' not in st.session_state:
#         st.session_state.projects = [{
#             'name': '',
#             'description': '',
#             'technologies': '',
#             'link': ''
#         }]
    
#     # Skills
#     if 'skills' not in st.session_state:
#         st.session_state.skills = {
#             'programming': '',
#             'frameworks': '',
#             'tools': '',
#             'languages': '',
#             'certifications': ''
#         }
    
#     # Template settings
#     if 'template_settings' not in st.session_state:
#         st.session_state.template_settings = {
#             'template': 'simple',
#             'color': 'blue',
#             'font': 'Arial'
#         }
    
#     # AI settings - ENABLED BY DEFAULT
#     if 'ai_enabled' not in st.session_state:
#         st.session_state.ai_enabled = True
    
#     if 'ai_strength' not in st.session_state:
#         st.session_state.ai_strength = 2

# init_session_state()

# # Title and Header
# st.markdown('<h1 class="main-header">🎓 College Resume Builder</h1>', unsafe_allow_html=True)
# st.markdown('<p class="sub-header">Create professional LaTeX resumes in minutes • AI-powered enhancements</p>', unsafe_allow_html=True)

# # Sidebar
# with st.sidebar:
#     st.image("https://img.icons8.com/color/96/000000/resume.png", width=80)
#     st.markdown("### Resume Settings")
    
#     # Template selection
#     try:
#         templates = get_available_templates()
#         if templates:
#             selected_template = st.selectbox(
#                 "📄 Template Style",
#                 list(templates.keys()),
#                 format_func=lambda x: templates[x]['name'],
#                 index=0,
#                 key="sidebar_template_select"
#             )
#             st.session_state.template_settings['template'] = selected_template
#     except:
#         st.error("Error loading templates")
    
#     # Color scheme
#     colors = {
#         'blue': 'Professional Blue',
#         'navy': 'Deep Navy',
#         'green': 'Forest Green',
#         'purple': 'Royal Purple',
#         'red': 'Crimson Red',
#         'black': 'Classic Black'
#     }
#     selected_color = st.selectbox(
#         "🎨 Color Theme",
#         list(colors.keys()),
#         format_func=lambda x: colors[x],
#         index=0,
#         key="sidebar_color_select"
#     )
#     st.session_state.template_settings['color'] = selected_color
    
#     # Font selection
#     fonts = ['Arial', 'Times New Roman', 'Helvetica', 'Palatino', 'Computer Modern']
#     selected_font = st.selectbox("🔤 Font Family", fonts, index=0, key="sidebar_font_select")
#     st.session_state.template_settings['font'] = selected_font
    
#     st.divider()
    
#     # AI Settings - ENABLED!
#     st.markdown("### 🤖 AI Assistant")
    
#     ai_enabled = st.toggle("Enable AI Features", value=True, help="AI will enhance text when you click the Enhance button", key="sidebar_ai_toggle")
#     st.session_state.ai_enabled = ai_enabled
    
#     if ai_enabled:
#         st.success("✅ AI enhancement enabled")
        
#         ai_strength = st.select_slider(
#             "AI Enhancement Level",
#             options=[1, 2, 3],
#             value=2,
#             format_func=lambda x: {1: "Light", 2: "Medium", 3: "Strong"}[x],
#             key="sidebar_ai_strength"
#         )
#         st.session_state.ai_strength = ai_strength
        
#         st.caption("💡 Click the ✨ Enhance button to improve text with AI")
#         st.caption("• AI only changes what you explicitly enhance")
#         st.caption("• No automatic formatting")
#         st.caption("• Your text stays exactly as typed unless enhanced")
#     else:
#         st.info("ℹ️ AI enhancement disabled")
    
#     st.divider()
    
#     # Quick Actions
#     st.markdown("### ⚡ Quick Actions")
    
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("🔄 Reset Form", use_container_width=True, key="sidebar_reset_btn"):
#             for key in list(st.session_state.keys()):
#                 if key != 'resume_id':
#                     del st.session_state[key]
#             init_session_state()
#             st.rerun()
    
#     with col2:
#         if st.button("📋 Example Data", use_container_width=True, key="sidebar_example_btn"):
#             # Fill with example data - UPDATED with LeetCode
#             st.session_state.personal_info = {
#                 'name': 'John Doe',
#                 'email': 'john.doe@college.edu',
#                 'phone': '+1 (123) 456-7890',
#                 'linkedin': 'linkedin.com/in/johndoe',
#                 'github': 'github.com/johndoe',
#                 'leetcode': 'leetcode.com/u/johndoe',  # Added LeetCode
#                 'portfolio': 'johndoe.dev',
#                 'objective': 'Computer Science student with expertise in full-stack development and machine learning. Seeking internship opportunities to apply technical skills in real-world projects.'
#             }
#             st.session_state.education = [{
#                 'institution': 'University of Technology',
#                 'degree': 'B.Tech in Computer Science',
#                 'gpa': '3.8/4.0',
#                 'years': '2021 - 2025',
#                 'location': 'City, State',
#                 'achievements': 'Dean\'s List, Academic Scholarship'
#             }]
#             st.session_state.experience = [{
#                 'company': 'Tech Company Inc.',
#                 'position': 'Software Developer Intern',
#                 'years': 'Jun 2023 - Aug 2023',
#                 'location': 'Remote',
#                 'description': '• Developed web applications using React and Node.js\n• Implemented REST APIs and database schemas\n• Collaborated with team using Git and Agile methodology'
#             }]
#             st.session_state.projects = [{
#                 'name': 'E-commerce Website',
#                 'description': '• Built full-stack e-commerce platform with user authentication\n• Integrated payment gateway and inventory management\n• Deployed on AWS with CI/CD pipeline',
#                 'technologies': 'React, Node.js, MongoDB, AWS',
#                 'link': 'github.com/johndoe/ecommerce'
#             }]
#             st.session_state.skills = {
#                 'programming': 'Python, Java, JavaScript, C++, SQL',
#                 'frameworks': 'React, Node.js, TensorFlow, Django, Spring Boot',
#                 'tools': 'Git, Docker, AWS, VS Code, JIRA',
#                 'languages': 'English (Fluent), Spanish (Intermediate)',
#                 'certifications': 'AWS Certified Developer, Google Data Analytics'
#             }
#             st.rerun()

# # Main Content - Tabs
# tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
#     "👤 Personal", "🎓 Education", "💼 Experience", 
#     "🚀 Projects", "🛠️ Skills", "📄 Generate"
# ])

# # Tab 1: Personal Information - UPDATED with LeetCode
# with tab1:
#     st.markdown("### 👤 Personal Information")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.session_state.personal_info['name'] = st.text_input(
#             "Full Name *",
#             value=st.session_state.personal_info['name'],
#             placeholder="John Doe",
#             key="personal_name"
#         )
        
#         st.session_state.personal_info['email'] = st.text_input(
#             "Email *",
#             value=st.session_state.personal_info['email'],
#             placeholder="john.doe@college.edu",
#             key="personal_email"
#         )
        
#         st.session_state.personal_info['phone'] = st.text_input(
#             "Phone",
#             value=st.session_state.personal_info['phone'],
#             placeholder="+1 (123) 456-7890",
#             key="personal_phone"
#         )
    
#     with col2:
#         st.session_state.personal_info['linkedin'] = st.text_input(
#             "LinkedIn URL",
#             value=st.session_state.personal_info['linkedin'],
#             placeholder="linkedin.com/in/username",
#             key="personal_linkedin"
#         )
        
#         st.session_state.personal_info['github'] = st.text_input(
#             "GitHub URL",
#             value=st.session_state.personal_info['github'],
#             placeholder="github.com/username",
#             key="personal_github"
#         )
        
#         # NEW: LeetCode input field
#         st.session_state.personal_info['leetcode'] = st.text_input(
#             "LeetCode URL",
#             value=st.session_state.personal_info.get('leetcode', ''),
#             placeholder="leetcode.com/u/username",
#             key="personal_leetcode",
#             help="Your LeetCode profile URL (optional)"
#         )
        
#         st.session_state.personal_info['portfolio'] = st.text_input(
#             "Portfolio Website",
#             value=st.session_state.personal_info['portfolio'],
#             placeholder="yourportfolio.dev",
#             key="personal_portfolio"
#         )
    
#     # Professional Summary with AI Enhancement
#     st.markdown("### 📝 Professional Summary")
    
#     summary_col1, summary_col2 = st.columns([4, 1])
#     with summary_col1:
#         objective = st.text_area(
#             "Write a brief professional summary (2-3 sentences)",
#             value=st.session_state.personal_info['objective'],
#             height=120,
#             placeholder="Describe your career goals, key skills, and what you're seeking...",
#             key="personal_objective"
#         )
#     with summary_col2:
#         if st.session_state.ai_enabled and objective.strip():
#             if st.button("✨ Enhance", key="personal_enhance_summary", use_container_width=True):
#                 with st.spinner("AI is enhancing..."):
#                     try:
#                         enhanced = safe_enhance_text_with_ai(
#                             objective,
#                             context="Resume summary for college student",
#                             enhancement_type="summary"
#                         )
#                         if enhanced and enhanced != objective:
#                             st.session_state.personal_info['objective'] = enhanced
#                             st.success("Summary enhanced!")
#                             st.rerun()
#                         else:
#                             st.warning("AI didn't change the text")
#                     except Exception as e:
#                         st.error(f"AI enhancement failed: {str(e)}")
    
#     st.session_state.personal_info['objective'] = objective

# # Tab 2: Education
# with tab2:
#     st.markdown("### 🎓 Education")
    
#     for i, edu in enumerate(st.session_state.education):
#         with st.expander(f"Education {i+1}", expanded=i==0):
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 st.session_state.education[i]['institution'] = st.text_input(
#                     f"Institution {i+1} *",
#                     value=edu['institution'],
#                     key=f"edu_inst_{i}",
#                     placeholder="University Name"
#                 )
                
#                 st.session_state.education[i]['degree'] = st.text_input(
#                     f"Degree {i+1} *",
#                     value=edu['degree'],
#                     key=f"edu_degree_{i}",
#                     placeholder="B.Tech in Computer Science"
#                 )
                
#                 st.session_state.education[i]['gpa'] = st.text_input(
#                     f"GPA {i+1}",
#                     value=edu['gpa'],
#                     key=f"edu_gpa_{i}",
#                     placeholder="3.8/4.0"
#                 )
            
#             with col2:
#                 st.session_state.education[i]['years'] = st.text_input(
#                     f"Years {i+1} *",
#                     value=edu['years'],
#                     key=f"edu_years_{i}",
#                     placeholder="2021 - 2025"
#                 )
                
#                 st.session_state.education[i]['location'] = st.text_input(
#                     f"Location {i+1}",
#                     value=edu['location'],
#                     key=f"edu_location_{i}",
#                     placeholder="City, State"
#                 )
            
#             # Achievements with AI help
#             achievement_col1, achievement_col2 = st.columns([4, 1])
#             with achievement_col1:
#                 achievements = st.text_area(
#                     f"Achievements & Awards {i+1}",
#                     value=edu['achievements'],
#                     key=f"edu_achievements_{i}",
#                     height=80,
#                     placeholder="Dean's List, Scholarships, Honors, etc."
#                 )
#             with achievement_col2:
#                 if st.session_state.ai_enabled and achievements.strip():
#                     if st.button("✨ Enhance", key=f"edu_enhance_achievements_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     achievements,
#                                     context="Academic achievements for resume",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != achievements:
#                                     st.session_state.education[i]['achievements'] = enhanced
#                                     st.success("Achievements enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("AI didn't change the text")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.education[i]['achievements'] = achievements
    
#     # Add/Remove Education buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Education", use_container_width=True, key="edu_add_btn"):
#             st.session_state.education.append({
#                 'institution': '',
#                 'degree': '',
#                 'gpa': '',
#                 'years': '',
#                 'location': '',
#                 'achievements': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.education) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="edu_remove_btn"):
#                 st.session_state.education.pop()
#                 st.rerun()

# # Tab 3: Experience
# with tab3:
#     st.markdown("### 💼 Work Experience")
    
#     for i, exp in enumerate(st.session_state.experience):
#         with st.expander(f"Experience {i+1}", expanded=i==0):
#             col1, col2 = st.columns(2)
            
#             with col1:
#                 st.session_state.experience[i]['company'] = st.text_input(
#                     f"Company {i+1} *",
#                     value=exp['company'],
#                     key=f"exp_company_{i}",
#                     placeholder="Company Name"
#                 )
                
#                 st.session_state.experience[i]['position'] = st.text_input(
#                     f"Position {i+1} *",
#                     value=exp['position'],
#                     key=f"exp_position_{i}",
#                     placeholder="Software Developer Intern"
#                 )
            
#             with col2:
#                 st.session_state.experience[i]['years'] = st.text_input(
#                     f"Duration {i+1} *",
#                     value=exp['years'],
#                     key=f"exp_years_{i}",
#                     placeholder="Jun 2023 - Aug 2023"
#                 )
                
#                 st.session_state.experience[i]['location'] = st.text_input(
#                     f"Location {i+1}",
#                     value=exp['location'],
#                     key=f"exp_location_{i}",
#                     placeholder="Remote / City, State"
#                 )
            
#             # Description with AI enhancement
#             desc_col1, desc_col2 = st.columns([4, 1])
#             with desc_col1:
#                 description = st.text_area(
#                     f"Responsibilities & Achievements {i+1} *",
#                     value=exp['description'],
#                     key=f"exp_description_{i}",
#                     height=100,
#                     placeholder="• Developed features using Python and React\n• Optimized database queries improving performance by 30%\n• Collaborated with team using Agile methodology"
#                 )
#             with desc_col2:
#                 if st.session_state.ai_enabled and description.strip():
#                     if st.button("✨ Enhance", key=f"exp_enhance_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     description,
#                                     context=f"{exp['position']} at {exp['company']}",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != description:
#                                     st.session_state.experience[i]['description'] = enhanced
#                                     st.success("Experience enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("AI didn't change the text")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.experience[i]['description'] = description
    
#     # Add/Remove Experience buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Experience", use_container_width=True, key="exp_add_btn"):
#             st.session_state.experience.append({
#                 'company': '',
#                 'position': '',
#                 'years': '',
#                 'location': '',
#                 'description': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.experience) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="exp_remove_btn"):
#                 st.session_state.experience.pop()
#                 st.rerun()

# # Tab 4: Projects
# with tab4:
#     st.markdown("### 🚀 Projects")
    
#     for i, proj in enumerate(st.session_state.projects):
#         with st.expander(f"Project {i+1}", expanded=i==0):
#             st.session_state.projects[i]['name'] = st.text_input(
#                 f"Project Name {i+1} *",
#                 value=proj['name'],
#                 key=f"proj_name_{i}",
#                 placeholder="E-commerce Website"
#             )
            
#             # Description with AI enhancement
#             desc_col1, desc_col2 = st.columns([4, 1])
#             with desc_col1:
#                 description = st.text_area(
#                     f"Project Description {i+1} *",
#                     value=proj['description'],
#                     key=f"proj_desc_{i}",
#                     height=100,
#                     placeholder="• Built full-stack e-commerce platform with React and Node.js\n• Implemented user authentication and payment gateway\n• Deployed on AWS with CI/CD pipeline"
#                 )
#             with desc_col2:
#                 if st.session_state.ai_enabled and description.strip():
#                     if st.button("✨ Enhance", key=f"proj_enhance_{i}", use_container_width=True):
#                         with st.spinner("AI is enhancing..."):
#                             try:
#                                 enhanced = safe_enhance_text_with_ai(
#                                     description,
#                                     context=f"Project: {proj['name']}",
#                                     enhancement_type="bullet"
#                                 )
#                                 if enhanced and enhanced != description:
#                                     st.session_state.projects[i]['description'] = enhanced
#                                     st.success("Project description enhanced!")
#                                     st.rerun()
#                                 else:
#                                     st.warning("AI didn't change the text")
#                             except Exception as e:
#                                 st.error(f"AI enhancement failed")
            
#             st.session_state.projects[i]['description'] = description
            
#             col1, col2 = st.columns(2)
#             with col1:
#                 st.session_state.projects[i]['technologies'] = st.text_input(
#                     f"Technologies Used {i+1}",
#                     value=proj['technologies'],
#                     key=f"proj_tech_{i}",
#                     placeholder="React, Node.js, MongoDB, AWS"
#                 )
#             with col2:
#                 st.session_state.projects[i]['link'] = st.text_input(
#                     f"Project Link {i+1}",
#                     value=proj['link'],
#                     key=f"proj_link_{i}",
#                     placeholder="github.com/username/project"
#                 )
    
#     # Add/Remove Project buttons
#     col1, col2 = st.columns(2)
#     with col1:
#         if st.button("➕ Add Project", use_container_width=True, key="proj_add_btn"):
#             st.session_state.projects.append({
#                 'name': '',
#                 'description': '',
#                 'technologies': '',
#                 'link': ''
#             })
#             st.rerun()
#     with col2:
#         if len(st.session_state.projects) > 1:
#             if st.button("➖ Remove Last", use_container_width=True, key="proj_remove_btn"):
#                 st.session_state.projects.pop()
#                 st.rerun()

# # Tab 5: Skills
# with tab5:
#     st.markdown("### 🛠️ Skills & Certifications")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         st.markdown("#### 💻 Technical Skills")
        
#         programming = st.text_area(
#             "Programming Languages",
#             value=st.session_state.skills['programming'],
#             height=80,
#             placeholder="Python, Java, JavaScript, C++, SQL",
#             key="skills_programming"
#         )
#         st.session_state.skills['programming'] = programming
        
#         frameworks = st.text_area(
#             "Frameworks & Libraries",
#             value=st.session_state.skills['frameworks'],
#             height=80,
#             placeholder="React, Node.js, TensorFlow, Django, Spring Boot",
#             key="skills_frameworks"
#         )
#         st.session_state.skills['frameworks'] = frameworks
        
#         tools = st.text_area(
#             "Tools & Platforms",
#             value=st.session_state.skills['tools'],
#             height=80,
#             placeholder="Git, Docker, AWS, VS Code, JIRA",
#             key="skills_tools"
#         )
#         st.session_state.skills['tools'] = tools
    
#     with col2:
#         st.markdown("#### 📚 Other Skills")
        
#         languages = st.text_area(
#             "Languages",
#             value=st.session_state.skills['languages'],
#             height=80,
#             placeholder="English (Fluent), Spanish (Intermediate), Hindi (Native)",
#             key="skills_languages"
#         )
#         st.session_state.skills['languages'] = languages
        
#         certifications = st.text_area(
#             "Certifications",
#             value=st.session_state.skills['certifications'],
#             height=80,
#             placeholder="AWS Certified Developer, Google Data Analytics, Scrum Master",
#             key="skills_certifications"
#         )
#         st.session_state.skills['certifications'] = certifications
        
#         # AI skill suggestion
#         if st.session_state.ai_enabled:
#             if st.button("💡 Suggest Skills", use_container_width=True, key="skills_suggest_btn"):
#                 education = st.session_state.education[0]['degree'] if st.session_state.education else "Computer Science"
#                 with st.spinner("AI is suggesting skills..."):
#                     try:
#                         if AI_AVAILABLE:
#                             enhancer = get_enhancer()
#                             if enhancer and enhancer.is_available():
#                                 prompt = f"""Suggest ONLY actual skills for a {education} student.
#                                 Return ONLY a comma-separated list of 5-8 relevant skills.
#                                 Format: Skill1, Skill2, Skill3"""
                                
#                                 response = enhancer.model.generate_content(prompt)
#                                 suggested = response.text.strip()
                                
#                                 if suggested:
#                                     st.markdown("#### 🤖 Suggested Skills:")
#                                     st.info(suggested)
                                    
#                                     # Option to apply suggestions
#                                     if st.button("Apply to Programming Skills", key="skills_apply_suggestions_btn"):
#                                         st.session_state.skills['programming'] = suggested
#                                         st.success("Skills applied!")
#                                         st.rerun()
#                     except Exception as e:
#                         st.warning(f"Could not fetch AI suggestions")

# # Tab 6: Generate Resume - UPDATED with LeetCode in resume_data
# with tab6:
#     st.markdown("### 📄 Generate & Download Resume")
    
#     # Validation
#     required_fields = [
#         (st.session_state.personal_info['name'], "Full Name"),
#         (st.session_state.personal_info['email'], "Email"),
#     ]
    
#     missing_fields = [field for value, field in required_fields if not value.strip()]
    
#     if missing_fields:
#         st.error(f"⚠️ Please fill: {', '.join(missing_fields)}")
    
#     # Show AI status
#     if st.session_state.ai_enabled:
#         ai_status = "✅ AI Enhancement: **ENABLED**"
#         ai_help = "Click the ✨ Enhance button on any section to improve text with AI."
#     else:
#         ai_status = "⚠️ AI Enhancement: **DISABLED**"
#         ai_help = "Enable AI in sidebar for enhancement features."
    
#     st.markdown(f"""
#     <div class="ai-improvement">
#     <strong>{ai_status}</strong><br>
#     <small>{ai_help}</small>
#     </div>
#     """, unsafe_allow_html=True)
    
#     # Generate button
#     if st.button("🚀 Generate Resume PDF", type="primary", use_container_width=True, disabled=bool(missing_fields), key="generate_pdf_btn"):
#         with st.spinner("Generating your professional resume..."):
#             try:
#                 # Prepare data - UPDATED with LeetCode
#                 resume_data = {
#                     'personal': {
#                         'name': st.session_state.personal_info.get('name', ''),
#                         'email': st.session_state.personal_info.get('email', ''),
#                         'phone': st.session_state.personal_info.get('phone', ''),
#                         'linkedin': st.session_state.personal_info.get('linkedin', ''),
#                         'github': st.session_state.personal_info.get('github', ''),
#                         'leetcode': st.session_state.personal_info.get('leetcode', ''),  # Added LeetCode
#                         'portfolio': st.session_state.personal_info.get('portfolio', ''),
#                         'objective': st.session_state.personal_info.get('objective', '')
#                     },
#                     'education': [],
#                     'experience': [],
#                     'projects': [],
#                     'skills': {
#                         'programming': st.session_state.skills.get('programming', ''),
#                         'frameworks': st.session_state.skills.get('frameworks', ''),
#                         'tools': st.session_state.skills.get('tools', ''),
#                         'languages': st.session_state.skills.get('languages', ''),
#                         'certifications': st.session_state.skills.get('certifications', '')
#                     },
#                     'template': {
#                         'template': st.session_state.template_settings.get('template', 'simple'),
#                         'color': st.session_state.template_settings.get('color', 'blue'),
#                         'font': st.session_state.template_settings.get('font', 'Arial')
#                     },
#                     'metadata': {
#                         'generated_date': datetime.now().strftime("%Y-%m-%d %H:%M"),
#                         'resume_id': st.session_state.resume_id
#                     }
#                 }
                
#                 # Add education entries
#                 for edu in st.session_state.education:
#                     if edu.get('institution') or edu.get('degree'):
#                         resume_data['education'].append({
#                             'institution': edu.get('institution', ''),
#                             'degree': edu.get('degree', ''),
#                             'gpa': edu.get('gpa', ''),
#                             'years': edu.get('years', ''),
#                             'location': edu.get('location', ''),
#                             'achievements': edu.get('achievements', '')
#                         })
                
#                 # Add experience entries
#                 for exp in st.session_state.experience:
#                     if exp.get('company') or exp.get('position'):
#                         resume_data['experience'].append({
#                             'company': exp.get('company', ''),
#                             'position': exp.get('position', ''),
#                             'years': exp.get('years', ''),
#                             'location': exp.get('location', ''),
#                             'description': exp.get('description', '')
#                         })
                
#                 # Add project entries
#                 for proj in st.session_state.projects:
#                     if proj.get('name'):
#                         resume_data['projects'].append({
#                             'name': proj.get('name', ''),
#                             'description': proj.get('description', ''),
#                             'technologies': proj.get('technologies', ''),
#                             'link': proj.get('link', '')
#                         })
                
#                 # NO AUTOMATIC AI ENHANCEMENT DURING GENERATION
#                 # Resume uses EXACTLY what user typed or explicitly enhanced
                
#                 # Generate LaTeX
#                 latex_content = fill_latex_template(resume_data)
                
#                 # Show preview
#                 with st.expander("👁️ LaTeX Preview", expanded=False):
#                     st.code(latex_content[:500] + "..." if len(latex_content) > 500 else latex_content, language="latex")
                
#                 # Create temp directory
#                 temp_dir = tempfile.mkdtemp()
#                 latex_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.tex")
#                 pdf_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.pdf")
                
#                 # Save LaTeX file
#                 with open(latex_file, 'w', encoding='utf-8') as f:
#                     f.write(latex_content)
                
#                 # Try to compile with tectonic
#                 try:
#                     # Check if tectonic exists
#                     try:
#                         subprocess.run(["tectonic", "--version"], capture_output=True, check=True)
#                         tectonic_exists = True
#                     except:
#                         tectonic_exists = False
                    
#                     if not tectonic_exists:
#                         raise FileNotFoundError("Tectonic not found")
                    
#                     st.info("🔄 Compiling LaTeX to PDF...")
                    
#                     # Compile
#                     result = subprocess.run(
#                         ["tectonic", "-X", "compile", latex_file, "--outdir", temp_dir],
#                         capture_output=True,
#                         text=True,
#                         timeout=30
#                     )
                    
#                     if result.returncode == 0 and os.path.exists(pdf_file):
#                         # Read PDF
#                         with open(pdf_file, "rb") as f:
#                             pdf_bytes = f.read()
                        
#                         # Create filename
#                         file_name = f"Resume_{st.session_state.personal_info['name'].replace(' ', '_')}.pdf"
                        
#                         # SUCCESS
#                         st.success("✅ Resume generated successfully!")
                        
#                         # Download button
#                         st.download_button(
#                             label="📥 Download PDF Resume",
#                             data=pdf_bytes,
#                             file_name=file_name,
#                             mime="application/pdf",
#                             use_container_width=True,
#                             type="primary",
#                             key="download_pdf_btn"
#                         )
                        
#                         # Cleanup
#                         try:
#                             shutil.rmtree(temp_dir)
#                         except:
#                             pass
                        
#                     else:
#                         # Compilation failed
#                         st.error("❌ PDF compilation failed")
                        
#                         # Offer LaTeX file
#                         st.download_button(
#                             label="📄 Download LaTeX File",
#                             data=latex_content,
#                             file_name=f"resume_{st.session_state.resume_id}.tex",
#                             mime="text/plain",
#                             use_container_width=True,
#                             key="download_latex_fallback_btn"
#                         )
                
#                 except FileNotFoundError:
#                     st.error("❌ Tectonic not found")
                    
#                     # Offer LaTeX file
#                     st.download_button(
#                         label="📄 Download LaTeX File",
#                         data=latex_content,
#                         file_name=f"resume_{st.session_state.resume_id}.tex",
#                         mime="text/plain",
#                         use_container_width=True,
#                         key="download_latex_tectonic_error_btn"
#                     )
                
#                 except Exception as e:
#                     st.error(f"❌ Error: {str(e)}")
                    
#                     # Always offer LaTeX file
#                     st.download_button(
#                         label="📄 Download LaTeX File",
#                         data=latex_content,
#                         file_name=f"resume_{st.session_state.resume_id}.tex",
#                         mime="text/plain",
#                         use_container_width=True,
#                         key="download_latex_general_error_btn"
#                     )
            
#             except Exception as e:
#                 st.error(f"❌ Error: {str(e)}")

# # Footer
# st.markdown("---")
# st.markdown("*Built with Streamlit • Uses LaTeX for professional formatting*")


# edited certifications paart

import streamlit as st

# set_page_config MUST be the FIRST Streamlit command
st.set_page_config(
    page_title="College Resume Builder",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Now import other modules
import os
import subprocess
import uuid
import re
from datetime import datetime
import tempfile
import shutil
import json

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Now import your utilities
from utils.latex_generator import fill_latex_template, get_available_templates

# IMPORTANT: Import AI enhancer safely with try-catch
try:
    from utils.ai_enhancer import get_enhancer, enhance_text_with_ai, is_ai_available
    AI_AVAILABLE = True
except Exception as e:
    st.warning(f"⚠️ Note: AI features may be limited. Error: {str(e)[:100]}")
    AI_AVAILABLE = True  # Still try to use AI, but handle gracefully

# Custom CSS - This comes AFTER set_page_config
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        color: #4B5563;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton button {
        width: 100%;
        border-radius: 8px;
        font-weight: bold;
    }
    .stDownloadButton button {
        background-color: #10B981 !important;
        color: white !important;
    }
    .section-box {
        padding: 1.5rem;
        border-radius: 10px;
        border: 1px solid #E5E7EB;
        margin-bottom: 1rem;
        background-color: #F9FAFB;
    }
    .ai-badge {
        background-color: #DBEAFE;
        color: #1E40AF;
        padding: 0.2rem 0.5rem;
        border-radius: 4px;
        font-size: 0.8rem;
        font-weight: bold;
    }
    .ai-improvement {
        background-color: #F0F9FF;
        border-left: 4px solid #3B82F6;
        padding: 10px;
        margin: 10px 0;
        border-radius: 4px;
    }
    .warning-box {
        background-color: #FEF3C7;
        border-left: 4px solid #F59E0B;
        padding: 10px;
        margin: 10px 0;
        border-radius: 4px;
    }
    .cert-item {
        padding: 0.5rem;
        margin: 0.25rem 0;
        background-color: #F9FAFB;
        border-radius: 4px;
        border-left: 3px solid #1E3A8A;
    }
    .cert-link-input {
        font-family: monospace;
    }
</style>
""", unsafe_allow_html=True)

def safe_enhance_text_with_ai(text, context="", enhancement_type=""):
    """ONLY use AI enhancement - no manual fallback"""
    try:
        if AI_AVAILABLE:
            # Direct call to AI enhancement
            enhanced = enhance_text_with_ai(text, context, enhancement_type)
            # Only return if AI actually changed something
            if enhanced and enhanced != text:
                return enhanced
    except Exception as e:
        # If AI fails, return original text UNCHANGED
        pass
    # Return original text if AI didn't change it or failed
    return text

# Initialize session state
def init_session_state():
    if 'resume_id' not in st.session_state:
        st.session_state.resume_id = str(uuid.uuid4())[:8]
    
    # Personal Info - UPDATED with LeetCode
    if 'personal_info' not in st.session_state:
        st.session_state.personal_info = {
            'name': '',
            'email': '',
            'phone': '',
            'linkedin': '',
            'github': '',
            'leetcode': '',  # Added LeetCode
            'portfolio': '',
            'objective': ''
        }
    
    # Education
    if 'education' not in st.session_state:
        st.session_state.education = [{
            'institution': '',
            'degree': '',
            'gpa': '',
            'years': '',
            'location': '',
            'achievements': ''
        }]
    
    # Experience
    if 'experience' not in st.session_state:
        st.session_state.experience = [{
            'company': '',
            'position': '',
            'years': '',
            'location': '',
            'description': ''
        }]
    
    # Projects
    if 'projects' not in st.session_state:
        st.session_state.projects = [{
            'name': '',
            'description': '',
            'technologies': '',
            'link': ''
        }]
    
    # Skills - UPDATED with certifications list
    if 'skills' not in st.session_state:
        st.session_state.skills = {
            'programming': '',
            'frameworks': '',
            'tools': '',
            'languages': '',
            'certifications': []  # Changed from string to list
        }
    
    # Template settings
    if 'template_settings' not in st.session_state:
        st.session_state.template_settings = {
            'template': 'simple',
            'color': 'blue',
            'font': 'Arial'
        }
    
    # AI settings - ENABLED BY DEFAULT
    if 'ai_enabled' not in st.session_state:
        st.session_state.ai_enabled = True
    
    if 'ai_strength' not in st.session_state:
        st.session_state.ai_strength = 2

init_session_state()

# Title and Header
st.markdown('<h1 class="main-header">🎓CV Genius</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Create professional LaTeX resumes in minutes • AI-powered enhancements</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/resume.png", width=80)
    st.markdown("### Resume Settings")
    
    # Template selection
    try:
        templates = get_available_templates()
        if templates:
            selected_template = st.selectbox(
                "📄 Template Style",
                list(templates.keys()),
                format_func=lambda x: templates[x]['name'],
                index=0,
                key="sidebar_template_select"
            )
            st.session_state.template_settings['template'] = selected_template
    except:
        st.error("Error loading templates")
    
    # Color scheme
    colors = {
        'blue': 'Professional Blue',
        'navy': 'Deep Navy',
        'green': 'Forest Green',
        'purple': 'Royal Purple',
        'red': 'Crimson Red',
        'black': 'Classic Black'
    }
    selected_color = st.selectbox(
        "🎨 Color Theme",
        list(colors.keys()),
        format_func=lambda x: colors[x],
        index=0,
        key="sidebar_color_select"
    )
    st.session_state.template_settings['color'] = selected_color
    
    # Font selection
    fonts = ['Arial', 'Times New Roman', 'Helvetica', 'Palatino', 'Computer Modern']
    selected_font = st.selectbox("🔤 Font Family", fonts, index=0, key="sidebar_font_select")
    st.session_state.template_settings['font'] = selected_font
    
    st.divider()
    
    # AI Settings - ENABLED!
    st.markdown("### 🤖 AI Assistant")
    
    ai_enabled = st.toggle("Enable AI Features", value=True, help="AI will enhance text when you click the Enhance button", key="sidebar_ai_toggle")
    st.session_state.ai_enabled = ai_enabled
    
    if ai_enabled:
        st.success("✅ AI enhancement enabled")
        
        ai_strength = st.select_slider(
            "AI Enhancement Level",
            options=[1, 2, 3],
            value=2,
            format_func=lambda x: {1: "Light", 2: "Medium", 3: "Strong"}[x],
            key="sidebar_ai_strength"
        )
        st.session_state.ai_strength = ai_strength
        
        st.caption("💡 Click the ✨ Enhance button to improve text with AI")
        st.caption("• AI only changes what you explicitly enhance")
        st.caption("• No automatic formatting")
        st.caption("• Your text stays exactly as typed unless enhanced")
    else:
        st.info("ℹ️ AI enhancement disabled")
    
    st.divider()
    
    # Quick Actions
    st.markdown("### ⚡ Quick Actions")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 Reset Form", use_container_width=True, key="sidebar_reset_btn"):
            for key in list(st.session_state.keys()):
                if key != 'resume_id':
                    del st.session_state[key]
            init_session_state()
            st.rerun()
    
    with col2:
        if st.button("📋 Example Data", use_container_width=True, key="sidebar_example_btn"):
            # Fill with example data - UPDATED with LeetCode
            st.session_state.personal_info = {
                'name': 'John Doe',
                'email': 'john.doe@college.edu',
                'phone': '+1 (123) 456-7890',
                'linkedin': 'linkedin.com/in/johndoe',
                'github': 'github.com/johndoe',
                'leetcode': 'leetcode.com/u/johndoe',  # Added LeetCode
                'portfolio': 'johndoe.dev',
                'objective': 'Computer Science student with expertise in full-stack development and machine learning. Seeking internship opportunities to apply technical skills in real-world projects.'
            }
            st.session_state.education = [{
                'institution': 'University of Technology',
                'degree': 'B.Tech in Computer Science',
                'gpa': '10.0/10.0',
                'years': '2021 - 2025',
                'location': 'City, State',
                'achievements': 'Dean\'s List, Academic Scholarship'
            }]
            st.session_state.experience = [{
                'company': 'Tech Company Inc.',
                'position': 'Software Developer Intern',
                'years': 'Jun 2023 - Aug 2023',
                'location': 'Remote',
                'description': '• Developed web applications using React and Node.js\n• Implemented REST APIs and database schemas\n• Collaborated with team using Git and Agile methodology'
            }]
            st.session_state.projects = [{
                'name': 'E-commerce Website',
                'description': '• Built full-stack e-commerce platform with user authentication\n• Integrated payment gateway and inventory management\n• Deployed on AWS with CI/CD pipeline',
                'technologies': 'React, Node.js, MongoDB, AWS',
                'link': 'github.com/johndoe/ecommerce'
            }]
            st.session_state.skills = {
                'programming': 'Python, Java, JavaScript, C++, SQL',
                'frameworks': 'React, Node.js, TensorFlow, Django, Spring Boot',
                'tools': 'Git, Docker, AWS, VS Code, JIRA',
                'languages': 'English (Fluent), Spanish (Intermediate)',
                'certifications': [
                    {
                        'name': 'AWS Certified Developer',
                        'link': 'https://aws.amazon.com/certification/'
                    },
                    {
                        'name': 'Google Data Analytics Professional Certificate',
                        'link': 'https://coursera.org/verify/professional-cert/123456'
                    }
                ]
            }
            st.rerun()

# Main Content - Tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "👤 Personal", "🎓 Education", "💼 Experience", 
    "🚀 Projects", "🛠️ Skills", "📄 Generate"
])

# Tab 1: Personal Information - UPDATED with LeetCode
with tab1:
    st.markdown("### 👤 Personal Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.session_state.personal_info['name'] = st.text_input(
            "Full Name *",
            value=st.session_state.personal_info['name'],
            placeholder="John Doe",
            key="personal_name"
        )
        
        st.session_state.personal_info['email'] = st.text_input(
            "Email *",
            value=st.session_state.personal_info['email'],
            placeholder="john.doe@college.edu",
            key="personal_email"
        )
        
        st.session_state.personal_info['phone'] = st.text_input(
            "Phone",
            value=st.session_state.personal_info['phone'],
            placeholder="+1 (123) 456-7890",
            key="personal_phone"
        )
    
    with col2:
        st.session_state.personal_info['linkedin'] = st.text_input(
            "LinkedIn URL",
            value=st.session_state.personal_info['linkedin'],
            placeholder="linkedin.com/in/username",
            key="personal_linkedin"
        )
        
        st.session_state.personal_info['github'] = st.text_input(
            "GitHub URL",
            value=st.session_state.personal_info['github'],
            placeholder="github.com/username",
            key="personal_github"
        )
        
        # NEW: LeetCode input field
        st.session_state.personal_info['leetcode'] = st.text_input(
            "LeetCode URL",
            value=st.session_state.personal_info.get('leetcode', ''),
            placeholder="leetcode.com/u/username",
            key="personal_leetcode",
            help="Your LeetCode profile URL (optional)"
        )
        
        st.session_state.personal_info['portfolio'] = st.text_input(
            "Portfolio Website",
            value=st.session_state.personal_info['portfolio'],
            placeholder="yourportfolio.dev",
            key="personal_portfolio"
        )
    
    # Professional Summary with AI Enhancement
    st.markdown("### 📝 Professional Summary")
    
    summary_col1, summary_col2 = st.columns([4, 1])
    with summary_col1:
        objective = st.text_area(
            "Write a brief professional summary (2-3 sentences)",
            value=st.session_state.personal_info['objective'],
            height=120,
            placeholder="Describe your career goals, key skills, and what you're seeking...",
            key="personal_objective"
        )
    with summary_col2:
        if st.session_state.ai_enabled and objective.strip():
            if st.button("✨ Enhance", key="personal_enhance_summary", use_container_width=True):
                with st.spinner("AI is enhancing..."):
                    try:
                        enhanced = safe_enhance_text_with_ai(
                            objective,
                            context="Resume summary for college student",
                            enhancement_type="summary"
                        )
                        if enhanced and enhanced != objective:
                            st.session_state.personal_info['objective'] = enhanced
                            st.success("Summary enhanced!")
                            st.rerun()
                        else:
                            st.warning("AI didn't change the text")
                    except Exception as e:
                        st.error(f"AI enhancement failed: {str(e)}")
    
    st.session_state.personal_info['objective'] = objective

# Tab 2: Education
with tab2:
    st.markdown("### 🎓 Education")
    
    for i, edu in enumerate(st.session_state.education):
        with st.expander(f"Education {i+1}", expanded=i==0):
            col1, col2 = st.columns(2)
            
            with col1:
                st.session_state.education[i]['institution'] = st.text_input(
                    f"Institution {i+1} *",
                    value=edu['institution'],
                    key=f"edu_inst_{i}",
                    placeholder="University Name"
                )
                
                st.session_state.education[i]['degree'] = st.text_input(
                    f"Degree {i+1} *",
                    value=edu['degree'],
                    key=f"edu_degree_{i}",
                    placeholder="B.Tech in Computer Science"
                )
                
                st.session_state.education[i]['gpa'] = st.text_input(
                    f"GPA {i+1}",
                    value=edu['gpa'],
                    key=f"edu_gpa_{i}",
                    placeholder="10.0/10.0"
                )
            
            with col2:
                st.session_state.education[i]['years'] = st.text_input(
                    f"Years {i+1} *",
                    value=edu['years'],
                    key=f"edu_years_{i}",
                    placeholder="2021 - 2025"
                )
                
                st.session_state.education[i]['location'] = st.text_input(
                    f"Location {i+1}",
                    value=edu['location'],
                    key=f"edu_location_{i}",
                    placeholder="City, State"
                )
            
            # Achievements with AI help
            achievement_col1, achievement_col2 = st.columns([4, 1])
            with achievement_col1:
                achievements = st.text_area(
                    f"Achievements & Awards {i+1}",
                    value=edu['achievements'],
                    key=f"edu_achievements_{i}",
                    height=80,
                    placeholder="Dean's List, Scholarships, Honors, etc."
                )
            with achievement_col2:
                if st.session_state.ai_enabled and achievements.strip():
                    if st.button("✨ Enhance", key=f"edu_enhance_achievements_{i}", use_container_width=True):
                        with st.spinner("AI is enhancing..."):
                            try:
                                enhanced = safe_enhance_text_with_ai(
                                    achievements,
                                    context="Academic achievements for resume",
                                    enhancement_type="bullet"
                                )
                                if enhanced and enhanced != achievements:
                                    st.session_state.education[i]['achievements'] = enhanced
                                    st.success("Achievements enhanced!")
                                    st.rerun()
                                else:
                                    st.warning("AI didn't change the text")
                            except Exception as e:
                                st.error(f"AI enhancement failed")
            
            st.session_state.education[i]['achievements'] = achievements
    
    # Add/Remove Education buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("➕ Add Education", use_container_width=True, key="edu_add_btn"):
            st.session_state.education.append({
                'institution': '',
                'degree': '',
                'gpa': '',
                'years': '',
                'location': '',
                'achievements': ''
            })
            st.rerun()
    with col2:
        if len(st.session_state.education) > 1:
            if st.button("➖ Remove Last", use_container_width=True, key="edu_remove_btn"):
                st.session_state.education.pop()
                st.rerun()

# Tab 3: Experience
with tab3:
    st.markdown("### 💼 Work Experience")
    
    for i, exp in enumerate(st.session_state.experience):
        with st.expander(f"Experience {i+1}", expanded=i==0):
            col1, col2 = st.columns(2)
            
            with col1:
                st.session_state.experience[i]['company'] = st.text_input(
                    f"Company {i+1} *",
                    value=exp['company'],
                    key=f"exp_company_{i}",
                    placeholder="Company Name"
                )
                
                st.session_state.experience[i]['position'] = st.text_input(
                    f"Position {i+1} *",
                    value=exp['position'],
                    key=f"exp_position_{i}",
                    placeholder="Software Developer Intern"
                )
            
            with col2:
                st.session_state.experience[i]['years'] = st.text_input(
                    f"Duration {i+1} *",
                    value=exp['years'],
                    key=f"exp_years_{i}",
                    placeholder="Jun 2023 - Aug 2023"
                )
                
                st.session_state.experience[i]['location'] = st.text_input(
                    f"Location {i+1}",
                    value=exp['location'],
                    key=f"exp_location_{i}",
                    placeholder="Remote / City, State"
                )
            
            # Description with AI enhancement
            desc_col1, desc_col2 = st.columns([4, 1])
            with desc_col1:
                description = st.text_area(
                    f"Responsibilities & Achievements {i+1} *",
                    value=exp['description'],
                    key=f"exp_description_{i}",
                    height=100,
                    placeholder="• Developed features using Python and React\n• Optimized database queries improving performance by 30%\n• Collaborated with team using Agile methodology"
                )
            with desc_col2:
                if st.session_state.ai_enabled and description.strip():
                    if st.button("✨ Enhance", key=f"exp_enhance_{i}", use_container_width=True):
                        with st.spinner("AI is enhancing..."):
                            try:
                                enhanced = safe_enhance_text_with_ai(
                                    description,
                                    context=f"{exp['position']} at {exp['company']}",
                                    enhancement_type="bullet"
                                )
                                if enhanced and enhanced != description:
                                    st.session_state.experience[i]['description'] = enhanced
                                    st.success("Experience enhanced!")
                                    st.rerun()
                                else:
                                    st.warning("AI didn't change the text")
                            except Exception as e:
                                st.error(f"AI enhancement failed")
            
            st.session_state.experience[i]['description'] = description
    
    # Add/Remove Experience buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("➕ Add Experience", use_container_width=True, key="exp_add_btn"):
            st.session_state.experience.append({
                'company': '',
                'position': '',
                'years': '',
                'location': '',
                'description': ''
            })
            st.rerun()
    with col2:
        if len(st.session_state.experience) > 1:
            if st.button("➖ Remove Last", use_container_width=True, key="exp_remove_btn"):
                st.session_state.experience.pop()
                st.rerun()

# Tab 4: Projects
with tab4:
    st.markdown("### 🚀 Projects")
    
    for i, proj in enumerate(st.session_state.projects):
        with st.expander(f"Project {i+1}", expanded=i==0):
            st.session_state.projects[i]['name'] = st.text_input(
                f"Project Name {i+1} *",
                value=proj['name'],
                key=f"proj_name_{i}",
                placeholder="E-commerce Website"
            )
            
            # Description with AI enhancement
            desc_col1, desc_col2 = st.columns([4, 1])
            with desc_col1:
                description = st.text_area(
                    f"Project Description {i+1} *",
                    value=proj['description'],
                    key=f"proj_desc_{i}",
                    height=100,
                    placeholder="• Built full-stack e-commerce platform with React and Node.js\n• Implemented user authentication and payment gateway\n• Deployed on AWS with CI/CD pipeline"
                )
            with desc_col2:
                if st.session_state.ai_enabled and description.strip():
                    if st.button("✨ Enhance", key=f"proj_enhance_{i}", use_container_width=True):
                        with st.spinner("AI is enhancing..."):
                            try:
                                enhanced = safe_enhance_text_with_ai(
                                    description,
                                    context=f"Project: {proj['name']}",
                                    enhancement_type="bullet"
                                )
                                if enhanced and enhanced != description:
                                    st.session_state.projects[i]['description'] = enhanced
                                    st.success("Project description enhanced!")
                                    st.rerun()
                                else:
                                    st.warning("AI didn't change the text")
                            except Exception as e:
                                st.error(f"AI enhancement failed")
            
            st.session_state.projects[i]['description'] = description
            
            col1, col2 = st.columns(2)
            with col1:
                st.session_state.projects[i]['technologies'] = st.text_input(
                    f"Technologies Used {i+1}",
                    value=proj['technologies'],
                    key=f"proj_tech_{i}",
                    placeholder="React, Node.js, MongoDB, AWS"
                )
            with col2:
                st.session_state.projects[i]['link'] = st.text_input(
                    f"Project Link {i+1}",
                    value=proj['link'],
                    key=f"proj_link_{i}",
                    placeholder="github.com/username/project"
                )
    
    # Add/Remove Project buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("➕ Add Project", use_container_width=True, key="proj_add_btn"):
            st.session_state.projects.append({
                'name': '',
                'description': '',
                'technologies': '',
                'link': ''
            })
            st.rerun()
    with col2:
        if len(st.session_state.projects) > 1:
            if st.button("➖ Remove Last", use_container_width=True, key="proj_remove_btn"):
                st.session_state.projects.pop()
                st.rerun()

# Tab 5: Skills - UPDATED with certifications as list
with tab5:
    st.markdown("### 🛠️ Skills & Certifications")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 💻 Technical Skills")
        
        programming = st.text_area(
            "Programming Languages",
            value=st.session_state.skills['programming'],
            height=80,
            placeholder="Python, Java, JavaScript, C++, SQL",
            key="skills_programming"
        )
        st.session_state.skills['programming'] = programming
        
        frameworks = st.text_area(
            "Frameworks & Libraries",
            value=st.session_state.skills['frameworks'],
            height=80,
            placeholder="React, Node.js, TensorFlow, Django, Spring Boot",
            key="skills_frameworks"
        )
        st.session_state.skills['frameworks'] = frameworks
        
        tools = st.text_area(
            "Tools & Platforms",
            value=st.session_state.skills['tools'],
            height=80,
            placeholder="Git, Docker, AWS, VS Code, JIRA",
            key="skills_tools"
        )
        st.session_state.skills['tools'] = tools
    
    with col2:
        st.markdown("#### 📚 Other Skills")
        
        languages = st.text_area(
            "Languages",
            value=st.session_state.skills['languages'],
            height=80,
            placeholder="English (Fluent), Spanish (Intermediate), Hindi (Native)",
            key="skills_languages"
        )
        st.session_state.skills['languages'] = languages
        
        # UPDATED: Certifications section with list and links
        st.markdown("#### 📜 Certifications")
        st.caption("Add your certifications with optional links")
        
        # Initialize certifications as list if it's still a string
        if isinstance(st.session_state.skills.get('certifications'), str):
            st.session_state.skills['certifications'] = []
        
        # Display existing certifications
        certs_to_remove = []
        for idx, cert in enumerate(st.session_state.skills['certifications']):
            with st.container():
                st.markdown(f"<div class='cert-item'>", unsafe_allow_html=True)
                col1, col2, col3 = st.columns([3, 2, 1])
                
                with col1:
                    cert['name'] = st.text_input(
                        f"Certification Name",
                        value=cert.get('name', ''),
                        key=f"cert_name_{idx}",
                        label_visibility="collapsed",
                        placeholder="e.g., AWS Certified Developer"
                    )
                
                with col2:
                    cert['link'] = st.text_input(
                        f"Certification Link",
                        value=cert.get('link', ''),
                        key=f"cert_link_{idx}",
                        label_visibility="collapsed",
                        placeholder="https://... (optional)",
                        help="Full URL including https://"
                    )
                
                with col3:
                    if st.button("🗑️", key=f"remove_cert_{idx}", help="Remove this certification"):
                        certs_to_remove.append(idx)
                
                st.markdown("</div>", unsafe_allow_html=True)
        
        # Remove marked certifications
        if certs_to_remove:
            for idx in reversed(certs_to_remove):
                st.session_state.skills['certifications'].pop(idx)
            st.rerun()
        
        # Add new certification button
        col1, col2, col3 = st.columns([3, 2, 1])
        with col1:
            if st.button("➕ Add Certification", use_container_width=True, key="add_cert_btn"):
                st.session_state.skills['certifications'].append({
                    'name': '',
                    'link': ''
                })
                st.rerun()
        
        # AI skill suggestion (unchanged)
        if st.session_state.ai_enabled:
            if st.button("💡 Suggest Skills", use_container_width=True, key="skills_suggest_btn"):
                education = st.session_state.education[0]['degree'] if st.session_state.education else "Computer Science"
                with st.spinner("AI is suggesting skills..."):
                    try:
                        if AI_AVAILABLE:
                            enhancer = get_enhancer()
                            if enhancer and enhancer.is_available():
                                prompt = f"""Suggest ONLY actual skills for a {education} student.
                                Return ONLY a comma-separated list of 5-8 relevant skills.
                                Format: Skill1, Skill2, Skill3"""
                                
                                response = enhancer.model.generate_content(prompt)
                                suggested = response.text.strip()
                                
                                if suggested:
                                    st.markdown("#### 🤖 Suggested Skills:")
                                    st.info(suggested)
                                    
                                    # Option to apply suggestions
                                    if st.button("Apply to Programming Skills", key="skills_apply_suggestions_btn"):
                                        st.session_state.skills['programming'] = suggested
                                        st.success("Skills applied!")
                                        st.rerun()
                    except Exception as e:
                        st.warning(f"Could not fetch AI suggestions")

# Tab 6: Generate Resume - UPDATED with certifications as list
with tab6:
    st.markdown("### 📄 Generate & Download Resume")
    
    # Validation
    required_fields = [
        (st.session_state.personal_info['name'], "Full Name"),
        (st.session_state.personal_info['email'], "Email"),
    ]
    
    missing_fields = [field for value, field in required_fields if not value.strip()]
    
    if missing_fields:
        st.error(f"⚠️ Please fill: {', '.join(missing_fields)}")
    
    # Show AI status
    if st.session_state.ai_enabled:
        ai_status = "✅ AI Enhancement: **ENABLED**"
        ai_help = "Click the ✨ Enhance button on any section to improve text with AI."
    else:
        ai_status = "⚠️ AI Enhancement: **DISABLED**"
        ai_help = "Enable AI in sidebar for enhancement features."
    
    st.markdown(f"""
    <div class="ai-improvement">
    <strong>{ai_status}</strong><br>
    <small>{ai_help}</small>
    </div>
    """, unsafe_allow_html=True)
    
    # Generate button
    if st.button("🚀 Generate Resume PDF", type="primary", use_container_width=True, disabled=bool(missing_fields), key="generate_pdf_btn"):
        with st.spinner("Generating your professional resume..."):
            try:
                # Prepare data - UPDATED with certifications as list
                resume_data = {
                    'personal': {
                        'name': st.session_state.personal_info.get('name', ''),
                        'email': st.session_state.personal_info.get('email', ''),
                        'phone': st.session_state.personal_info.get('phone', ''),
                        'linkedin': st.session_state.personal_info.get('linkedin', ''),
                        'github': st.session_state.personal_info.get('github', ''),
                        'leetcode': st.session_state.personal_info.get('leetcode', ''),  # Added LeetCode
                        'portfolio': st.session_state.personal_info.get('portfolio', ''),
                        'objective': st.session_state.personal_info.get('objective', '')
                    },
                    'education': [],
                    'experience': [],
                    'projects': [],
                    'skills': {
                        'programming': st.session_state.skills.get('programming', ''),
                        'frameworks': st.session_state.skills.get('frameworks', ''),
                        'tools': st.session_state.skills.get('tools', ''),
                        'languages': st.session_state.skills.get('languages', ''),
                        'certifications': st.session_state.skills.get('certifications', [])  # Now a list
                    },
                    'template': {
                        'template': st.session_state.template_settings.get('template', 'simple'),
                        'color': st.session_state.template_settings.get('color', 'blue'),
                        'font': st.session_state.template_settings.get('font', 'Arial')
                    },
                    'metadata': {
                        'generated_date': datetime.now().strftime("%Y-%m-%d %H:%M"),
                        'resume_id': st.session_state.resume_id
                    }
                }
                
                # Add education entries
                for edu in st.session_state.education:
                    if edu.get('institution') or edu.get('degree'):
                        resume_data['education'].append({
                            'institution': edu.get('institution', ''),
                            'degree': edu.get('degree', ''),
                            'gpa': edu.get('gpa', ''),
                            'years': edu.get('years', ''),
                            'location': edu.get('location', ''),
                            'achievements': edu.get('achievements', '')
                        })
                
                # Add experience entries
                for exp in st.session_state.experience:
                    if exp.get('company') or exp.get('position'):
                        resume_data['experience'].append({
                            'company': exp.get('company', ''),
                            'position': exp.get('position', ''),
                            'years': exp.get('years', ''),
                            'location': exp.get('location', ''),
                            'description': exp.get('description', '')
                        })
                
                # Add project entries
                for proj in st.session_state.projects:
                    if proj.get('name'):
                        resume_data['projects'].append({
                            'name': proj.get('name', ''),
                            'description': proj.get('description', ''),
                            'technologies': proj.get('technologies', ''),
                            'link': proj.get('link', '')
                        })
                
                # NO AUTOMATIC AI ENHANCEMENT DURING GENERATION
                # Resume uses EXACTLY what user typed or explicitly enhanced
                
                # Generate LaTeX
                latex_content = fill_latex_template(resume_data)
                
                # Show preview
                with st.expander("👁️ LaTeX Preview", expanded=False):
                    st.code(latex_content[:500] + "..." if len(latex_content) > 500 else latex_content, language="latex")
                
                # Create temp directory
                temp_dir = tempfile.mkdtemp()
                latex_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.tex")
                pdf_file = os.path.join(temp_dir, f"resume_{st.session_state.resume_id}.pdf")
                
                # Save LaTeX file
                with open(latex_file, 'w', encoding='utf-8') as f:
                    f.write(latex_content)
                
                # Try to compile with tectonic
                try:
                    # Check if tectonic exists
                    try:
                        subprocess.run(["tectonic", "--version"], capture_output=True, check=True)
                        tectonic_exists = True
                    except:
                        tectonic_exists = False
                    
                    if not tectonic_exists:
                        raise FileNotFoundError("Tectonic not found")
                    
                    st.info("🔄 Compiling LaTeX to PDF...")
                    
                    # Compile
                    result = subprocess.run(
                        ["tectonic", "-X", "compile", latex_file, "--outdir", temp_dir],
                        capture_output=True,
                        text=True,
                        timeout=30
                    )
                    
                    if result.returncode == 0 and os.path.exists(pdf_file):
                        # Read PDF
                        with open(pdf_file, "rb") as f:
                            pdf_bytes = f.read()
                        
                        # Create filename
                        file_name = f"Resume_{st.session_state.personal_info['name'].replace(' ', '_')}.pdf"
                        
                        # SUCCESS
                        st.success("✅ Resume generated successfully!")
                        
                        # Download button
                        st.download_button(
                            label="📥 Download PDF Resume",
                            data=pdf_bytes,
                            file_name=file_name,
                            mime="application/pdf",
                            use_container_width=True,
                            type="primary",
                            key="download_pdf_btn"
                        )
                        
                        # Cleanup
                        try:
                            shutil.rmtree(temp_dir)
                        except:
                            pass
                        
                    else:
                        # Compilation failed
                        st.error("❌ PDF compilation failed")
                        
                        # Offer LaTeX file
                        st.download_button(
                            label="📄 Download LaTeX File",
                            data=latex_content,
                            file_name=f"resume_{st.session_state.resume_id}.tex",
                            mime="text/plain",
                            use_container_width=True,
                            key="download_latex_fallback_btn"
                        )
                
                except FileNotFoundError:
                    st.error("❌ Tectonic not found")
                    
                    # Offer LaTeX file
                    st.download_button(
                        label="📄 Download LaTeX File",
                        data=latex_content,
                        file_name=f"resume_{st.session_state.resume_id}.tex",
                        mime="text/plain",
                        use_container_width=True,
                        key="download_latex_tectonic_error_btn"
                    )
                
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    
                    # Always offer LaTeX file
                    st.download_button(
                        label="📄 Download LaTeX File",
                        data=latex_content,
                        file_name=f"resume_{st.session_state.resume_id}.tex",
                        mime="text/plain",
                        use_container_width=True,
                        key="download_latex_general_error_btn"
                    )
            
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

# Footer
st.markdown("---")
st.markdown("*Built with Streamlit • Uses LaTeX for professional formatting*")