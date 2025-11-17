"""
Simple form classes without Flask-WTF dependency
"""

class SimpleForm:
    def __init__(self, data=None):
        self.data = data or {}
    
    def validate(self):
        return True

class LoginForm(SimpleForm):
    pass

class RegisterForm(SimpleForm):
    pass

class InquiryForm(SimpleForm):
    pass

class ProductForm(SimpleForm):
    pass