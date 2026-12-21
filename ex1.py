class AuthService:
    def __init__(self, email, role, is_active):
        self.email = email
        self.role = role
        self.is_active = is_active
    def can_access(self):
        if self.is_active and self.role.lower() == 'admin':
            return True
        return False
    def email_validation(self):
        validation = self.email.find('@')
        if self.email and '@' in self.email and validation >= 0:
            return True
        return False

class Editor(AuthService):
    def __init__(self, email, role, is_active):
        super().__init__(email, role, is_active)
    def can_access(self):    
        if self.is_active and self.role.lower() == 'editor':
            return True            
        return False

James = AuthService('james@example.com', 'admin', True)
print(James.can_access())
ines = Editor('ines@example.com', 'editor', True)
print(ines.can_access())
pors = AuthService('pors@example.com', 'publisher', True)
print(pors.can_access())