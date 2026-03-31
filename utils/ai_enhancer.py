# import os
# import google.generativeai as genai
# from typing import List, Dict, Optional
# import streamlit as st
# import time
# import random

# class ResumeEnhancer:
#     def __init__(self, api_key: Optional[str] = None):
#         """Initialize Gemini AI for resume enhancement"""
#         self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        
#         # Remove quotes if present
#         if self.api_key:
#             self.api_key = self.api_key.strip().strip('"').strip("'")
        
#         print(f"\n🤖 AI INITIALIZATION:")
#         print(f"API Key loaded: {'✅ YES' if self.api_key else '❌ NO'}")
        
#         if not self.api_key:
#             print("❌ No API key. AI disabled.")
#             self.model = None
#             self.available = False
#             return
        
#         try:
#             genai.configure(api_key=self.api_key)
            
#             # Just try one model to check availability
#             try:
#                 print("📡 Checking AI availability...")
#                 self.model = genai.GenerativeModel('models/gemini-flash-latest')
#                 # Quick test
#                 test_response = self.model.generate_content("test")
#                 self.available = True
#                 print("✅ AI is available (quota permitting)")
#             except Exception as e:
#                 error_msg = str(e)
#                 if "429" in error_msg or "quota" in error_msg.lower():
#                     print("⚠️ API quota exceeded. AI will work when quota resets.")
#                 else:
#                     print(f"❌ AI unavailable: {error_msg[:80]}")
#                 self.model = None
#                 self.available = False
                        
#         except Exception as e:
#             print(f"❌ Failed to configure Gemini: {str(e)[:100]}")
#             self.model = None
#             self.available = False
    
#     def is_available(self):
#         """Check if AI is available"""
#         return self.available and self.model is not None
    
#     def enhance_text(self, text: str, context: str = "", enhancement_type: str = "general") -> str:
#         """
#         Enhance resume text using Gemini AI
#         """
#         if not self.is_available() or not text or not text.strip():
#             # Return original text - manual improvements will handle it
#             return text
        
#         print(f"\n🔧 Attempting AI enhancement...")
#         print(f"   Type: {enhancement_type}")
#         print(f"   Input: '{text[:60]}...'")
        
#         # Add delay to avoid rate limits
#         time.sleep(random.uniform(2.0, 3.0))
        
#         # Simple prompts
#         prompts = {
#             "summary": f"Professional resume summary: {text}",
#             "bullet": f"Resume bullet point: {text}",
#             "skill": f"Format skills: {text}",
#             "general": f"Improve for resume: {text}"
#         }
        
#         prompt = prompts.get(enhancement_type, prompts["general"])
        
#         try:
#             # Minimal API call
#             response = self.model.generate_content(
#                 prompt,
#                 generation_config={
#                     "temperature": 0.3,
#                     "max_output_tokens": 150,
#                 }
#             )
            
#             if response and response.text:
#                 enhanced = response.text.strip()
                
#                 # Basic cleanup
#                 enhanced = enhanced.replace('**', '').replace('*', '').strip()
#                 enhanced = enhanced.strip('"').strip("'").strip()
                
#                 # Remove AI prefixes
#                 prefixes = ["Sure,", "Certainly,", "Improved:", "Enhanced:", "Here is", "•", "- "]
#                 for prefix in prefixes:
#                     if enhanced.lower().startswith(prefix.lower()):
#                         enhanced = enhanced[len(prefix):].strip()
                
#                 if enhanced and len(enhanced) > 5:
#                     print(f"✅ AI returned: '{enhanced[:60]}...'")
#                     return enhanced
            
#         except Exception as e:
#             error_msg = str(e).lower()
#             if "429" in str(e) or "quota" in error_msg:
#                 print("⚠️ Quota exceeded - using manual formatting")
#             else:
#                 print(f"❌ AI error: {error_msg[:80]}")
        
#         # Return original for manual formatting
#         return text

# # Global instance
# _enhancer = None

# def get_enhancer():
#     """Get the AI enhancer instance"""
#     global _enhancer
#     if _enhancer is None:
#         _enhancer = ResumeEnhancer()
#     return _enhancer

# def is_ai_available():
#     """Check if AI is available"""
#     enhancer = get_enhancer()
#     return enhancer.is_available() if enhancer else False

# def enhance_text_with_ai(text, context="", enhancement_type="general"):
#     """Public function for AI enhancement"""
#     if not text or not text.strip():
#         return text
    
#     enhancer = get_enhancer()
#     if enhancer and enhancer.is_available():
#         return enhancer.enhance_text(text, context, enhancement_type)
#     return text






# ai_enhancer.py - SIMPLE ALWAYS-WORKS VERSION
# import os
# import re

# def manual_text_improvement(text):
#     """Always available text improvement"""
#     if not text or not text.strip():
#         return text
    
#     fixes = {
#         'btech': 'BTech', 'cse': 'CSE', 'ai': 'AI', 'ml': 'ML',
#         'gpa': 'GPA', 'html': 'HTML', 'css': 'CSS', 'js': 'JavaScript',
#         'sql': 'SQL', 'mongodb': 'MongoDB', 'express': 'Express.js',
#         'nodejs': 'Node.js', 'react': 'React', 'python': 'Python',
#         'java': 'Java', 'c++': 'C++', 'c': 'C', 'github': 'GitHub',
#         'linkedin': 'LinkedIn', 'vscode': 'VS Code', 'pycharm': 'PyCharm',
#         'english': 'English', 'hindi': 'Hindi', 'punjabi': 'Punjabi',
#     }
    
#     lines = text.split('\n')
#     improved = []
    
#     for line in lines:
#         line = line.strip()
#         if not line:
#             continue
        
#         # Fix pronouns
#         line = line.replace(' i ', ' I ').replace(" i'm ", " I'm ")
        
#         # Apply fixes
#         for wrong, right in fixes.items():
#             line = re.sub(r'\b' + re.escape(wrong) + r'\b', right, line, flags=re.IGNORECASE)
        
#         # Capitalize
#         if line and line[0].islower():
#             line = line[0].upper() + line[1:]
        
#         improved.append(line)
    
#     result = '\n'.join(improved)
    
#     # Fix comma lists
#     if ',' in result and '\n' not in result:
#         items = [item.strip() for item in result.split(',')]
#         items = [item[0].upper() + item[1:] if item and item[0].islower() else item for item in items]
#         result = ', '.join(items)
    
#     return result

# class ResumeEnhancer:
#     def __init__(self, api_key=None):
#         print("🤖 Using rule-based text improvement (always works)")
#         self.available = True
    
#     def is_available(self):
#         return True
    
#     def enhance_text(self, text, context="", enhancement_type="general"):
#         return manual_text_improvement(text)

# def get_enhancer():
#     return ResumeEnhancer()

# def is_ai_available():
#     return True

# def enhance_text_with_ai(text, context="", enhancement_type="general"):
#     return manual_text_improvement(text)








# ai_enhancer.py - COMPLETE SOLUTION
# ai_enhancer.py - COMPLETE HYBRID SOLUTION WITH LOCAL AI
# utils/ai_enhancer.py


# working well for short sentences

# import google.generativeai as genai
# import os
# import re

# # Configure Gemini
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# if GEMINI_API_KEY:
#     try:
#         genai.configure(api_key=GEMINI_API_KEY)
#         print(f"✅ Gemini configured with API key: {GEMINI_API_KEY[:10]}...")
#     except Exception as e:
#         print(f"❌ Failed to configure Gemini: {e}")

# class GeminiEnhancer:
#     def __init__(self):
#         self.model = None
#         self.available = False
#         self._initialize_model()
    
#     def _initialize_model(self):
#         """Initialize the Gemini model"""
#         try:
#             if not GEMINI_API_KEY:
#                 print("❌ No API key found in environment")
#                 return
            
#             # Use the correct model names from the available list
#             model_names = [
#                 'models/gemini-2.5-flash',  # Fast model from your list
#                 'models/gemini-2.5-pro',    # Pro model from your list
#                 'models/gemini-2.0-flash',  # Fallback
#                 'gemini-2.5-flash',          # Without prefix
#                 'gemini-2.5-pro',            # Without prefix
#             ]
            
#             for model_name in model_names:
#                 try:
#                     print(f"\n🔄 Trying model: {model_name}")
#                     self.model = genai.GenerativeModel(model_name)
#                     # Test the model with a simple prompt
#                     test_response = self.model.generate_content("Say 'OK' if you are working.")
#                     if test_response and test_response.text:
#                         print(f"✅ SUCCESS with {model_name}")
#                         print(f"   Response: {test_response.text[:50]}")
#                         self.available = True
#                         return
#                 except Exception as e:
#                     print(f"❌ Failed with {model_name}: {str(e)[:100]}")
#                     continue
            
#             print("\n❌ Could not initialize any Gemini model")
                
#         except Exception as e:
#             print(f"❌ Failed to initialize Gemini: {e}")
#             self.available = False
    
#     def is_available(self):
#         return self.available
    
#     def enhance_text(self, text, context="", enhancement_type="general"):
#         """
#         Enhance text using Gemini AI
#         Returns enhanced text or original if enhancement fails
#         """
#         if not self.available or not text or not text.strip():
#             return text
        
#         # Ultra-strict prompts that force single output
#         prompts = {
#             "summary": f"""You are a professional resume writer. Rewrite this resume summary to be more professional and impactful.

# IMPORTANT RULES:
# - Return ONLY the rewritten version
# - Do NOT include any explanations, options, or placeholder text
# - Do NOT say "Here are some options" or "You could write"
# - Just return the enhanced text directly

# Original: "{text}"

# Rewritten version:""",

#             "bullet": f"""You are a professional resume writer. Rewrite these bullet points to be more impactful and achievement-oriented.

# IMPORTANT RULES:
# - Return ONLY the rewritten bullet points
# - Do NOT include any explanations, options, or placeholder text
# - Do NOT say "Here are some options" or "You could write"
# - Keep the same bullet point structure
# - Just return the enhanced text directly

# Original: "{text}"

# Rewritten version:""",

#             "skill": f"""You are a professional resume writer. Format these skills professionally.

# IMPORTANT RULES:
# - Return ONLY the formatted skills list
# - Do NOT include any explanations, options, or placeholder text
# - Do NOT say "Here are some options" or "You could write"
# - Keep it as a comma-separated list
# - Just return the formatted skills directly

# Original: "{text}"

# Formatted version:""",

#             "general": f"""You are a professional resume writer. Rewrite this text to be more professional.

# IMPORTANT RULES:
# - Return ONLY the rewritten text
# - Do NOT include any explanations, options, or placeholder text
# - Do NOT say "Here are some options" or "You could write"
# - Just return the enhanced text directly

# Original: "{text}"

# Rewritten version:"""
#         }
        
#         prompt = prompts.get(enhancement_type, prompts["general"])
        
#         try:
#             print(f"\n📝 Enhancing: '{text[:50]}...'")
#             print(f"   🔄 Trying Gemini with {enhancement_type} prompt...")
            
#             # Set temperature to 0 for more consistent output
#             response = self.model.generate_content(
#                 prompt,
#                 generation_config=genai.types.GenerationConfig(
#                     temperature=0.1,
#                     max_output_tokens=500,
#                 )
#             )
            
#             if response and response.text:
#                 enhanced = response.text.strip()
#                 print(f"   ✅ Gemini response received")
#                 print(f"   📄 Response preview: '{enhanced[:100]}...'")
                
#                 # If the response starts with common option phrases, try to extract just the content
#                 if re.match(r'^(Here are|Here is|Option|I suggest|You could|Here are three)', enhanced, re.IGNORECASE):
#                     print("   ⚠️ Detected option text, attempting to extract...")
                    
#                     # Try to extract just the first option
#                     lines = enhanced.split('\n')
#                     for line in lines:
#                         # Look for bullet points or numbered options
#                         if re.match(r'^[•\-*\d\.]\s+', line):
#                             # Extract the actual content
#                             clean_line = re.sub(r'^[•\-*\d\.]\s+', '', line)
#                             enhanced = clean_line
#                             print(f"   ✅ Extracted from bullet: '{enhanced[:50]}...'")
#                             break
#                     else:
#                         # If no bullet points found, try to split by numbers
#                         parts = re.split(r'\d+\.\s+', enhanced)
#                         if len(parts) > 1:
#                             enhanced = parts[1].strip()
#                             print(f"   ✅ Extracted numbered option: '{enhanced[:50]}...'")
#                         else:
#                             # Take the first sentence
#                             sentences = re.split(r'[.!?]', enhanced)
#                             if sentences and len(sentences[0]) > 10:
#                                 enhanced = sentences[0] + '.'
#                                 print(f"   ✅ Extracted first sentence: '{enhanced[:50]}...'")
                
#                 # Aggressive cleanup
#                 # Remove any common prefix phrases
#                 enhanced = re.sub(r'^(Here are|Here is|Option \d:|\d\.|Option:|I would suggest|I recommend|You could write|Try this:)\s*', '', enhanced, flags=re.IGNORECASE)
                
#                 # Remove quotes
#                 enhanced = enhanced.strip('"\'')
                
#                 # Remove markdown
#                 enhanced = re.sub(r'^\*\*|\*\*$', '', enhanced)
                
#                 # If after cleanup it's empty or too short, return original
#                 if not enhanced or len(enhanced) < 10:
#                     print("   ⚠️ Cleanup resulted in empty text, returning original")
#                     return text
                
#                 print(f"   ✅ Final enhanced text: '{enhanced[:50]}...'")
#                 return enhanced
#             else:
#                 print("   ⚠️ Gemini returned empty response")
#                 return text
                
#         except Exception as e:
#             print(f"   ❌ Gemini error: {e}")
#             return text

# # Global enhancer instance
# _enhancer = None

# def get_enhancer():
#     """Get or create the global enhancer instance"""
#     global _enhancer
#     if _enhancer is None:
#         _enhancer = GeminiEnhancer()
#     return _enhancer

# def enhance_text_with_ai(text, context="", enhancement_type="general"):
#     """Convenience function to enhance text with AI"""
#     enhancer = get_enhancer()
#     return enhancer.enhance_text(text, context, enhancement_type)

# def is_ai_available():
#     """Check if AI is available"""
#     enhancer = get_enhancer()
#     return enhancer.is_available()



# utils/ai_enhancer.py

import google.generativeai as genai
import os
import re

# Configure Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        print(f"✅ Gemini configured with API key: {GEMINI_API_KEY[:10]}...")
    except Exception as e:
        print(f"❌ Failed to configure Gemini: {e}")

class GeminiEnhancer:
    def __init__(self):
        self.model = None
        self.available = False
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize the Gemini model"""
        try:
            if not GEMINI_API_KEY:
                print("❌ No API key found in environment")
                return
            
            # Use the correct model names from the available list
            model_names = [
                'models/gemini-2.5-flash',  # Fast model from your list
                'models/gemini-2.5-pro',    # Pro model from your list
                'models/gemini-2.0-flash',  # Fallback
                'gemini-2.5-flash',          # Without prefix
                'gemini-2.5-pro',            # Without prefix
            ]
            
            for model_name in model_names:
                try:
                    print(f"\n🔄 Trying model: {model_name}")
                    self.model = genai.GenerativeModel(model_name)
                    # Test the model with a simple prompt
                    test_response = self.model.generate_content("Say 'OK' if you are working.")
                    if test_response and test_response.text:
                        print(f"✅ SUCCESS with {model_name}")
                        print(f"   Response: {test_response.text[:50]}")
                        self.available = True
                        return
                except Exception as e:
                    print(f"❌ Failed with {model_name}: {str(e)[:100]}")
                    continue
            
            print("\n❌ Could not initialize any Gemini model")
                
        except Exception as e:
            print(f"❌ Failed to initialize Gemini: {e}")
            self.available = False
    
    def is_available(self):
        return self.available
    
    def enhance_text(self, text, context="", enhancement_type="general"):
        """
        Enhance text using Gemini AI
        Returns enhanced text or original if enhancement fails
        """
        if not self.available or not text or not text.strip():
            return text
        
        # Ultra-strict prompts that force single output
        prompts = {
            "summary": f"""You are a professional resume writer. Rewrite this resume summary to be more professional and impactful.

IMPORTANT RULES:
- Return ONLY the rewritten version
- Make it COMPLETE (2-3 full sentences)
- Do NOT include any explanations, options, or placeholder text
- Do NOT say "Here are some options" or "You could write"
- Just return the enhanced text directly

Original: "{text}"

Rewritten version (complete sentences):""",

            "bullet": f"""You are a professional resume writer. Rewrite these bullet points to be more impactful and achievement-oriented.

IMPORTANT RULES:
- Return ONLY the rewritten bullet points
- Keep EACH bullet point as a separate line starting with •
- Make sure each bullet point is COMPLETE
- Do NOT include any explanations, options, or placeholder text
- Do NOT say "Here are some options" or "You could write"
- Just return the enhanced text directly

Original: "{text}"

Rewritten bullet points:""",

            "skill": f"""You are a professional resume writer. Format these skills professionally.

IMPORTANT RULES:
- Return ONLY the formatted skills list
- Keep it as a comma-separated list
- Make sure the list is COMPLETE
- Do NOT include any explanations, options, or placeholder text
- Do NOT say "Here are some options" or "You could write"
- Just return the formatted skills directly

Original: "{text}"

Formatted skills:""",

            "general": f"""You are a professional resume writer. Rewrite this text to be more professional.

IMPORTANT RULES:
- Return ONLY the rewritten text
- Make sure it's COMPLETE
- Do NOT include any explanations, options, or placeholder text
- Do NOT say "Here are some options" or "You could write"
- Just return the enhanced text directly

Original: "{text}"

Rewritten version:"""
        }
        
        prompt = prompts.get(enhancement_type, prompts["general"])
        
        try:
            print(f"\n📝 Enhancing: '{text[:50]}...'")
            print(f"   🔄 Trying Gemini with {enhancement_type} prompt...")
            
            # Increase max_output_tokens for longer responses
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.1,
                    max_output_tokens=15000,  # Increased from 500
                )
            )
            
            if response and response.text:
                enhanced = response.text.strip()
                print(f"   ✅ Gemini response received")
                print(f"   📄 Response preview: '{enhanced[:100]}...'")
                
                # Check if response seems incomplete
                if enhanced.endswith(('...', 'Poss', 'Th', 'The', 'And', 'But', 'With')) or len(enhanced.split()) < 5:
                    print("   ⚠️ Response might be incomplete, trying again with different prompt...")
                    
                    # Try again with more explicit instruction
                    retry_prompt = f"""Complete this professional resume text. Make sure it's a complete thought.

Original to enhance: "{text}"

Write a COMPLETE professional version (2-3 full sentences):"""
                    
                    retry_response = self.model.generate_content(
                        retry_prompt,
                        generation_config=genai.types.GenerationConfig(
                            temperature=0.1,
                            max_output_tokens=5000,
                        )
                    )
                    
                    if retry_response and retry_response.text:
                        enhanced = retry_response.text.strip()
                        print(f"   ✅ Retry response: '{enhanced[:100]}...'")
                
                # If the response starts with common option phrases, try to extract just the content
                if re.match(r'^(Here are|Here is|Option|I suggest|You could|Here are three)', enhanced, re.IGNORECASE):
                    print("   ⚠️ Detected option text, attempting to extract...")
                    
                    # Try to extract just the first option
                    lines = enhanced.split('\n')
                    for line in lines:
                        # Look for bullet points or numbered options
                        if re.match(r'^[•\-*\d\.]\s+', line):
                            # Extract the actual content
                            clean_line = re.sub(r'^[•\-*\d\.]\s+', '', line)
                            enhanced = clean_line
                            print(f"   ✅ Extracted from bullet: '{enhanced[:50]}...'")
                            break
                    else:
                        # If no bullet points found, try to split by numbers
                        parts = re.split(r'\d+\.\s+', enhanced)
                        if len(parts) > 1:
                            enhanced = parts[1].strip()
                            print(f"   ✅ Extracted numbered option: '{enhanced[:50]}...'")
                        else:
                            # Take the first sentence
                            sentences = re.split(r'[.!?]', enhanced)
                            if sentences and len(sentences[0]) > 10:
                                enhanced = sentences[0] + '.'
                                print(f"   ✅ Extracted first sentence: '{enhanced[:50]}...'")
                
                # Aggressive cleanup
                # Remove any common prefix phrases
                enhanced = re.sub(r'^(Here are|Here is|Option \d:|\d\.|Option:|I would suggest|I recommend|You could write|Try this:)\s*', '', enhanced, flags=re.IGNORECASE)
                
                # Remove quotes
                enhanced = enhanced.strip('"\'')
                
                # Remove markdown
                enhanced = re.sub(r'^\*\*|\*\*$', '', enhanced)
                
                # If after cleanup it's empty or too short, return original
                if not enhanced or len(enhanced) < 10:
                    print("   ⚠️ Cleanup resulted in empty text, returning original")
                    return text
                
                print(f"   ✅ Final enhanced text: '{enhanced[:50]}...'")
                return enhanced
            else:
                print("   ⚠️ Gemini returned empty response")
                return text
                
        except Exception as e:
            print(f"   ❌ Gemini error: {e}")
            return text

# Global enhancer instance
_enhancer = None

def get_enhancer():
    """Get or create the global enhancer instance"""
    global _enhancer
    if _enhancer is None:
        _enhancer = GeminiEnhancer()
    return _enhancer

def enhance_text_with_ai(text, context="", enhancement_type="general"):
    """Convenience function to enhance text with AI"""
    enhancer = get_enhancer()
    return enhancer.enhance_text(text, context, enhancement_type)

def is_ai_available():
    """Check if AI is available"""
    enhancer = get_enhancer()
    return enhancer.is_available()