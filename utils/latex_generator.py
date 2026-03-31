# import os
# import jinja2
# from pathlib import Path
# from datetime import datetime

# def escape_latex(text):
#     """Escape special LaTeX characters"""
#     if not text:
#         return ""
    
#     text = str(text)
#     escapes = {
#         '&': r'\&',
#         '%': r'\%',
#         '$': r'\$',
#         '#': r'\#',
#         '_': r'\_',
#         '{': r'\{',
#         '}': r'\}',
#         '~': r'\textasciitilde{}',
#         '^': r'\^{}',
#         '\\': r'\textbackslash{}'
#     }
    
#     for char, escape in escapes.items():
#         text = text.replace(char, escape)
    
#     return text

# def format_bullets(text):
#     """Format bullet points for LaTeX"""
#     if not text:
#         return ""
    
#     lines = str(text).split('\n')
#     items = []
    
#     for line in lines:
#         line = line.strip()
#         if line:
#             if line.startswith(('•', '-', '*')):
#                 line = line[1:].strip()
#             items.append(escape_latex(line))
    
#     return items

# def get_available_templates():
#     """Get list of available LaTeX templates"""
#     templates_dir = Path("templates")
    
#     if not templates_dir.exists():
#         templates_dir.mkdir(exist_ok=True)
#         create_jinja_templates()
    
#     return {
#         'simple': {'name': 'Simple', 'description': 'Simple template'},
#         'academic': {'name': 'Academic', 'description': 'Academic template'}
#     }

# def create_jinja_templates():
#     """Create Jinja2 templates"""
#     templates_dir = Path("templates")
    
#     # Simple template with Jinja2 syntax
#     simple_template = r"""\documentclass[11pt,a4paper]{article}
# \usepackage[utf8]{inputenc}
# \usepackage{geometry}
# \usepackage{hyperref}
# \usepackage{enumitem}
# \usepackage{tabularx}
# \usepackage{xcolor}

# \geometry{left=1.5cm,right=1.5cm,top=1.5cm,bottom=1.5cm}

# \definecolor{primary}{RGB}{0, 102, 204}
# \hypersetup{
#     colorlinks=false,
#     urlcolor=black,
#     linkcolor=black
# }

# \setlist[itemize]{leftmargin=*, nosep}

# \begin{document}

# % Header
# \noindent
# \begin{minipage}[t]{0.7\textwidth}
#     {\Huge \textbf{ {{ name }} }}
    
#     \vspace{0.2cm}
#     \small
#     \href{mailto:{{ email }}}{ {{ email }} } \\
#     {% if phone %} {{ phone }} \\{% endif %}
#     {% if linkedin %}\href{ {{ linkedin }} }{LinkedIn} | {% endif %}
#     {% if github %}\href{ {{ github }} }{GitHub} | {% endif %}
#     {% if portfolio %}\href{ {{ portfolio }} }{Portfolio}{% endif %}
# \end{minipage}
# \hfill
# \begin{minipage}[t]{0.25\textwidth}
#     \raggedleft
#     \small
#     Generated: {{ date }}
# \end{minipage}

# \vspace{0.5cm}

# {% if objective %}
# \section*{\color{primary}Summary}
# {{ objective }}
# \vspace{0.3cm}
# {% endif %}

# {% if education %}
# \section*{\color{primary}Education}
# {% for edu in education %}
# \textbf{ {{ edu.institution }} }{% if edu.location %} \hfill {{ edu.location }}{% endif %}
# {% if edu.degree %}
# \newline
# {{ edu.degree }}{% if edu.years %} \hfill {{ edu.years }}{% endif %}
# {% endif %}
# {% if edu.gpa %}
# \newline
# GPA: {{ edu.gpa }}
# {% endif %}
# {% if edu.achievements %}
# \newline
# {{ edu.achievements }}
# {% endif %}
# \vspace{0.2cm}
# {% endfor %}
# {% endif %}

# {% if experience %}
# \section*{\color{primary}Experience}
# {% for exp in experience %}
# \textbf{ {{ exp.position }} }{% if exp.location %} \hfill {{ exp.location }}{% endif %}
# {% if exp.company %}
# \newline
# {{ exp.company }}{% if exp.years %} \hfill {{ exp.years }}{% endif %}
# {% endif %}
# {% if exp.description %}
# \begin{itemize}[leftmargin=*]
#     {% for item in exp.description_items %}
#     \item {{ item }}
#     {% endfor %}
# \end{itemize}
# {% endif %}
# \vspace{0.2cm}
# {% endfor %}
# {% endif %}

# {% if projects %}
# \section*{\color{primary}Projects}
# {% for proj in projects %}
# \textbf{ {{ proj.name }} }{% if proj.link %} \hfill \href{ {{ proj.link }} }{Link}{% endif %}
# {% if proj.technologies %}
# \newline
# \small \textit{Technologies: {{ proj.technologies }}}
# {% endif %}
# {% if proj.description %}
# \begin{itemize}[leftmargin=*]
#     {% for item in proj.description_items %}
#     \item {{ item }}
#     {% endfor %}
# \end{itemize}
# {% endif %}
# \vspace{0.2cm}
# {% endfor %}
# {% endif %}

# {% if has_skills %}
# \section*{\color{primary}Skills}
# \begin{tabularx}{\textwidth}{@{} >{\bfseries}l @{:\hspace{0.5em}} X@{}}
# {% if skills.programming %}Programming & {{ skills.programming }} \\{% endif %}
# {% if skills.frameworks %}Frameworks & {{ skills.frameworks }} \\{% endif %}
# {% if skills.tools %}Tools & {{ skills.tools }} \\{% endif %}
# {% if skills.languages %}Languages & {{ skills.languages }} \\{% endif %}
# {% if skills.certifications %}Certifications & {{ skills.certifications }} \\{% endif %}
# \end{tabularx}
# {% endif %}

# \end{document}"""
    
#     with open(templates_dir / "simple.jinja2", "w", encoding="utf-8") as f:
#         f.write(simple_template)

# def fill_latex_template(resume_data):
#     """Fill LaTeX template using Jinja2"""
#     templates_dir = Path("templates")
    
#     # Create template if it doesn't exist
#     if not (templates_dir / "simple.jinja2").exists():
#         create_jinja_templates()
    
#     # Prepare data for template
#     personal = resume_data['personal']
#     education = resume_data['education']
#     experience = resume_data['experience']
#     projects = resume_data['projects']
#     skills = resume_data['skills']
    
#     # Process data
#     template_data = {
#         'name': escape_latex(personal.get('name', '')),
#         'email': escape_latex(personal.get('email', '')),
#         'phone': escape_latex(personal.get('phone', '')),
#         'linkedin': escape_latex(personal.get('linkedin', '')),
#         'github': escape_latex(personal.get('github', '')),
#         'portfolio': escape_latex(personal.get('portfolio', '')),
#         'objective': escape_latex(personal.get('objective', '')),
#         'date': resume_data.get('metadata', {}).get('generated_date', datetime.now().strftime("%Y-%m-%d")),
        
#         'education': [],
#         'experience': [],
#         'projects': [],
#         'skills': {
#             'programming': escape_latex(skills.get('programming', '')),
#             'frameworks': escape_latex(skills.get('frameworks', '')),
#             'tools': escape_latex(skills.get('tools', '')),
#             'languages': escape_latex(skills.get('languages', '')),
#             'certifications': escape_latex(skills.get('certifications', ''))
#         },
#         'has_skills': any(skills.get(key) for key in ['programming', 'frameworks', 'tools', 'languages', 'certifications'])
#     }
    
#     # Process education
#     for edu in education:
#         if edu.get('institution') or edu.get('degree'):
#             template_data['education'].append({
#                 'institution': escape_latex(edu.get('institution', '')),
#                 'degree': escape_latex(edu.get('degree', '')),
#                 'years': escape_latex(edu.get('years', '')),
#                 'location': escape_latex(edu.get('location', '')),
#                 'gpa': escape_latex(edu.get('gpa', '')),
#                 'achievements': escape_latex(edu.get('achievements', ''))
#             })
    
#     # Process experience
#     for exp in experience:
#         if exp.get('position') or exp.get('company'):
#             template_data['experience'].append({
#                 'position': escape_latex(exp.get('position', '')),
#                 'company': escape_latex(exp.get('company', '')),
#                 'years': escape_latex(exp.get('years', '')),
#                 'location': escape_latex(exp.get('location', '')),
#                 'description': exp.get('description', ''),
#                 'description_items': format_bullets(exp.get('description', ''))
#             })
    
#     # Process projects
#     for proj in projects:
#         if proj.get('name'):
#             template_data['projects'].append({
#                 'name': escape_latex(proj.get('name', '')),
#                 'description': proj.get('description', ''),
#                 'description_items': format_bullets(proj.get('description', '')),
#                 'technologies': escape_latex(proj.get('technologies', '')),
#                 'link': escape_latex(proj.get('link', ''))
#             })
    
#     # Load and render template
#     env = jinja2.Environment(
#         loader=jinja2.FileSystemLoader(templates_dir),
#         autoescape=False,
#         trim_blocks=True,
#         lstrip_blocks=True
#     )
    
#     template = env.get_template("simple.jinja2")
#     return template.render(**template_data)



# import os
# import jinja2
# from pathlib import Path
# from datetime import datetime

# def escape_latex(text):
#     """Escape special LaTeX characters"""
#     if not text:
#         return ""
    
#     text = str(text)
#     escapes = {
#         '&': r'\&',
#         '%': r'\%',
#         '$': r'\$',
#         '#': r'\#',
#         '_': r'\_',
#         '{': r'\{',
#         '}': r'\}',
#         '~': r'\textasciitilde{}',
#         '^': r'\^{}',
#         '\\': r'\textbackslash{}'
#     }
    
#     for char, escape in escapes.items():
#         text = text.replace(char, escape)
    
#     return text

# def format_bullets(text):
#     """Format bullet points for LaTeX"""
#     if not text:
#         return ""
    
#     lines = str(text).split('\n')
#     items = []
    
#     for line in lines:
#         line = line.strip()
#         if line:
#             if line.startswith(('•', '-', '*')):
#                 line = line[1:].strip()
#             items.append(escape_latex(line))
    
#     return items

# def get_available_templates():
#     """Get list of available LaTeX templates"""
#     templates_dir = Path("templates")
    
#     if not templates_dir.exists():
#         templates_dir.mkdir(exist_ok=True)
#         create_jinja_templates()
    
#     return {
#         'simple': {'name': 'Simple', 'description': 'Simple template'},
#         'academic': {'name': 'Academic', 'description': 'Academic template'}
#     }

# def create_jinja_templates():
#     """Create Jinja2 templates"""
#     templates_dir = Path("templates")
    
#     # Simple template with Jinja2 syntax - UPDATED with LeetCode
#     simple_template = r"""\documentclass[11pt,a4paper]{article}
# \usepackage[utf8]{inputenc}
# \usepackage{geometry}
# \usepackage{hyperref}
# \usepackage{enumitem}
# \usepackage{tabularx}
# \usepackage{xcolor}

# \geometry{left=1.5cm,right=1.5cm,top=1.5cm,bottom=1.5cm}

# \definecolor{primary}{RGB}{0, 102, 204}
# \hypersetup{
#     colorlinks=false,
#     urlcolor=black,
#     linkcolor=black
# }

# \setlist[itemize]{leftmargin=*, nosep}

# \begin{document}

# % Header
# \noindent
# \begin{minipage}[t]{0.7\textwidth}
#     {\Huge \textbf{ {{ name }} }}
    
#     \vspace{0.2cm}
#     \small
#     \href{mailto:{{ email }}}{ {{ email }} } \\
#     {% if phone %} {{ phone }} \\{% endif %}
#     {% if linkedin %}\href{ {{ linkedin }} }{LinkedIn}{% endif %}
#     {% if github %}{% if linkedin %} | {% endif %}\href{ {{ github }} }{GitHub}{% endif %}
#     {% if leetcode %}{% if linkedin or github %} | {% endif %}\href{ {{ leetcode }} }{LeetCode}{% endif %}
#     {% if portfolio %}{% if linkedin or github or leetcode %} | {% endif %}\href{ {{ portfolio }} }{Portfolio}{% endif %}
# \end{minipage}
# \hfill
# \begin{minipage}[t]{0.25\textwidth}
#     \raggedleft
#     \small
#     Generated: {{ date }}
# \end{minipage}

# \vspace{0.5cm}

# {% if objective %}
# \section*{\color{primary}Summary}
# {{ objective }}
# \vspace{0.3cm}
# {% endif %}

# {% if education %}
# \section*{\color{primary}Education}
# {% for edu in education %}
# \textbf{ {{ edu.institution }} }{% if edu.location %} \hfill {{ edu.location }}{% endif %}
# {% if edu.degree %}
# \newline
# {{ edu.degree }}{% if edu.years %} \hfill {{ edu.years }}{% endif %}
# {% endif %}
# {% if edu.gpa %}
# \newline
# GPA: {{ edu.gpa }}
# {% endif %}
# {% if edu.achievements %}
# \newline
# {{ edu.achievements }}
# {% endif %}
# \vspace{0.2cm}
# {% endfor %}
# {% endif %}

# {% if experience %}
# \section*{\color{primary}Experience}
# {% for exp in experience %}
# \textbf{ {{ exp.position }} }{% if exp.location %} \hfill {{ exp.location }}{% endif %}
# {% if exp.company %}
# \newline
# {{ exp.company }}{% if exp.years %} \hfill {{ exp.years }}{% endif %}
# {% endif %}
# {% if exp.description %}
# \begin{itemize}[leftmargin=*]
#     {% for item in exp.description_items %}
#     \item {{ item }}
#     {% endfor %}
# \end{itemize}
# {% endif %}
# \vspace{0.2cm}
# {% endfor %}
# {% endif %}

# {% if projects %}
# \section*{\color{primary}Projects}
# {% for proj in projects %}
# \textbf{ {{ proj.name }} }{% if proj.link %} \hfill \href{ {{ proj.link }} }{Link}{% endif %}
# {% if proj.technologies %}
# \newline
# \small \textit{Technologies: {{ proj.technologies }}}
# {% endif %}
# {% if proj.description %}
# \begin{itemize}[leftmargin=*]
#     {% for item in proj.description_items %}
#     \item {{ item }}
#     {% endfor %}
# \end{itemize}
# {% endif %}
# \vspace{0.2cm}
# {% endfor %}
# {% endif %}

# {% if has_skills %}
# \section*{\color{primary}Skills}
# \begin{tabularx}{\textwidth}{@{} >{\bfseries}l @{:\hspace{0.5em}} X@{}}
# {% if skills.programming %}Programming & {{ skills.programming }} \\{% endif %}
# {% if skills.frameworks %}Frameworks & {{ skills.frameworks }} \\{% endif %}
# {% if skills.tools %}Tools & {{ skills.tools }} \\{% endif %}
# {% if skills.languages %}Languages & {{ skills.languages }} \\{% endif %}
# {% if skills.certifications %}Certifications & {{ skills.certifications }} \\{% endif %}
# \end{tabularx}
# {% endif %}

# \end{document}"""
    
#     with open(templates_dir / "simple.jinja2", "w", encoding="utf-8") as f:
#         f.write(simple_template)

# def fill_latex_template(resume_data):
#     """Fill LaTeX template using Jinja2"""
#     templates_dir = Path("templates")
    
#     # Create template if it doesn't exist
#     if not (templates_dir / "simple.jinja2").exists():
#         create_jinja_templates()
    
#     # Prepare data for template
#     personal = resume_data['personal']
#     education = resume_data['education']
#     experience = resume_data['experience']
#     projects = resume_data['projects']
#     skills = resume_data['skills']
    
#     # Process data - ADDED LEETCODE HERE!
#     template_data = {
#         'name': escape_latex(personal.get('name', '')),
#         'email': escape_latex(personal.get('email', '')),
#         'phone': escape_latex(personal.get('phone', '')),
#         'linkedin': escape_latex(personal.get('linkedin', '')),
#         'github': escape_latex(personal.get('github', '')),
#         'leetcode': escape_latex(personal.get('leetcode', '')),  # ADDED LEETCODE
#         'portfolio': escape_latex(personal.get('portfolio', '')),
#         'objective': escape_latex(personal.get('objective', '')),
#         'date': resume_data.get('metadata', {}).get('generated_date', datetime.now().strftime("%Y-%m-%d")),
        
#         'education': [],
#         'experience': [],
#         'projects': [],
#         'skills': {
#             'programming': escape_latex(skills.get('programming', '')),
#             'frameworks': escape_latex(skills.get('frameworks', '')),
#             'tools': escape_latex(skills.get('tools', '')),
#             'languages': escape_latex(skills.get('languages', '')),
#             'certifications': escape_latex(skills.get('certifications', ''))
#         },
#         'has_skills': any(skills.get(key) for key in ['programming', 'frameworks', 'tools', 'languages', 'certifications'])
#     }
    
#     # Process education
#     for edu in education:
#         if edu.get('institution') or edu.get('degree'):
#             template_data['education'].append({
#                 'institution': escape_latex(edu.get('institution', '')),
#                 'degree': escape_latex(edu.get('degree', '')),
#                 'years': escape_latex(edu.get('years', '')),
#                 'location': escape_latex(edu.get('location', '')),
#                 'gpa': escape_latex(edu.get('gpa', '')),
#                 'achievements': escape_latex(edu.get('achievements', ''))
#             })
    
#     # Process experience
#     for exp in experience:
#         if exp.get('position') or exp.get('company'):
#             template_data['experience'].append({
#                 'position': escape_latex(exp.get('position', '')),
#                 'company': escape_latex(exp.get('company', '')),
#                 'years': escape_latex(exp.get('years', '')),
#                 'location': escape_latex(exp.get('location', '')),
#                 'description': exp.get('description', ''),
#                 'description_items': format_bullets(exp.get('description', ''))
#             })
    
#     # Process projects
#     for proj in projects:
#         if proj.get('name'):
#             template_data['projects'].append({
#                 'name': escape_latex(proj.get('name', '')),
#                 'description': proj.get('description', ''),
#                 'description_items': format_bullets(proj.get('description', '')),
#                 'technologies': escape_latex(proj.get('technologies', '')),
#                 'link': escape_latex(proj.get('link', ''))
#             })
    
#     # Load and render template
#     env = jinja2.Environment(
#         loader=jinja2.FileSystemLoader(templates_dir),
#         autoescape=False,
#         trim_blocks=True,
#         lstrip_blocks=True
#     )
    
#     template = env.get_template("simple.jinja2")
#     return template.render(**template_data)


import os
import jinja2
from pathlib import Path
from datetime import datetime

def escape_latex(text):
    """Escape special LaTeX characters"""
    if not text:
        return ""
    
    text = str(text)
    escapes = {
        '&': r'\&',
        '%': r'\%',
        '$': r'\$',
        '#': r'\#',
        '_': r'\_',
        '{': r'\{',
        '}': r'\}',
        '~': r'\textasciitilde{}',
        '^': r'\^{}',
        '\\': r'\textbackslash{}'
    }
    
    for char, escape in escapes.items():
        text = text.replace(char, escape)
    
    return text

def format_bullets(text):
    """Format bullet points for LaTeX"""
    if not text:
        return []
    
    lines = str(text).split('\n')
    items = []
    
    for line in lines:
        line = line.strip()
        if line:
            if line.startswith(('•', '-', '*')):
                line = line[1:].strip()
            items.append(escape_latex(line))
    
    return items

def get_available_templates():
    """Get list of available LaTeX templates"""
    templates_dir = Path("templates")
    
    if not templates_dir.exists():
        templates_dir.mkdir(exist_ok=True)
    
    template_files = list(templates_dir.glob("*.jinja2"))
    templates = {}
    
    for template_file in template_files:
        name = template_file.stem
        templates[name] = {'name': name.capitalize(), 'description': f'{name.capitalize()} template'}
    
    return templates if templates else {'simple': {'name': 'Simple', 'description': 'Simple template'}}

def fill_latex_template(resume_data):
    """Fill LaTeX template using Jinja2"""
    templates_dir = Path("templates")
    
    # Prepare data for template
    personal = resume_data['personal']
    education = resume_data['education']
    experience = resume_data['experience']
    projects = resume_data['projects']
    skills = resume_data['skills']
    
    # Process certifications - handle both list and string formats
    certifications = skills.get('certifications', [])
    processed_certifications = []
    
    if isinstance(certifications, list):
        for cert in certifications:
            if isinstance(cert, dict):
                cert_name = cert.get('name', '')
                cert_link = cert.get('link', '')
                if cert_name:
                    processed_certifications.append({
                        'name': escape_latex(cert_name),
                        'link': escape_latex(cert_link) if cert_link else None
                    })
            elif isinstance(cert, str) and cert:
                # Handle legacy string format
                processed_certifications.append({
                    'name': escape_latex(cert),
                    'link': None
                })
    elif isinstance(certifications, str) and certifications:
        # Handle legacy string format (comma-separated or newline-separated)
        if '\n' in certifications:
            cert_list = certifications.split('\n')
        else:
            cert_list = certifications.split(',')
        
        for cert in cert_list:
            if cert.strip():
                processed_certifications.append({
                    'name': escape_latex(cert.strip()),
                    'link': None
                })
    
    # Process data - ADDED LEETCODE HERE!
    template_data = {
        'name': escape_latex(personal.get('name', '')),
        'email': escape_latex(personal.get('email', '')),
        'phone': escape_latex(personal.get('phone', '')),
        'linkedin': escape_latex(personal.get('linkedin', '')),
        'github': escape_latex(personal.get('github', '')),
        'leetcode': escape_latex(personal.get('leetcode', '')),  # ADDED LEETCODE
        'portfolio': escape_latex(personal.get('portfolio', '')),
        'objective': escape_latex(personal.get('objective', '')),
        'date': resume_data.get('metadata', {}).get('generated_date', datetime.now().strftime("%Y-%m-%d")),
        
        'education': [],
        'experience': [],
        'projects': [],
        'skills': {
            'programming': escape_latex(skills.get('programming', '')),
            'frameworks': escape_latex(skills.get('frameworks', '')),
            'tools': escape_latex(skills.get('tools', '')),
            'languages': escape_latex(skills.get('languages', ''))
        },
        'certifications': processed_certifications,
        'has_skills': any(skills.get(key) for key in ['programming', 'frameworks', 'tools', 'languages']) or bool(processed_certifications)
    }
    
    # Process education
    for edu in education:
        if edu.get('institution') or edu.get('degree'):
            template_data['education'].append({
                'institution': escape_latex(edu.get('institution', '')),
                'degree': escape_latex(edu.get('degree', '')),
                'years': escape_latex(edu.get('years', '')),
                'location': escape_latex(edu.get('location', '')),
                'gpa': escape_latex(edu.get('gpa', '')),
                'achievements': escape_latex(edu.get('achievements', ''))
            })
    
    # Process experience
    for exp in experience:
        if exp.get('position') or exp.get('company'):
            # Split description into bullet points if it contains bullet characters
            description = exp.get('description', '')
            description_items = format_bullets(description)
            
            template_data['experience'].append({
                'position': escape_latex(exp.get('position', '')),
                'company': escape_latex(exp.get('company', '')),
                'years': escape_latex(exp.get('years', '')),
                'location': escape_latex(exp.get('location', '')),
                'description': description,
                'description_items': description_items
            })
    
    # Process projects
    for proj in projects:
        if proj.get('name'):
            # Split description into bullet points if it contains bullet characters
            description = proj.get('description', '')
            description_items = format_bullets(description)
            
            template_data['projects'].append({
                'name': escape_latex(proj.get('name', '')),
                'description': description,
                'description_items': description_items,
                'technologies': escape_latex(proj.get('technologies', '')),
                'link': escape_latex(proj.get('link', ''))
            })
    
    # Get template name from resume_data or use default
    template_name = resume_data.get('template', {}).get('template', 'simple')
    
    # Load and render template
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(templates_dir),
        autoescape=False,
        trim_blocks=True,
        lstrip_blocks=True
    )
    
    try:
        template = env.get_template(f"{template_name}.jinja2")
    except:
        # Fallback to simple template
        template = env.get_template("simple.jinja2")
    
    return template.render(**template_data)