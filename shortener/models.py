from django.db import models
from django.core.exceptions import ValidationError
import string
import random
import re

class URL(models.Model):
    original_url = models.URLField()
    short_code = models.CharField(max_length=50, unique=True)
    is_custom = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        if not self.short_code:
            self.short_code = self.generate_short_code()
        elif self.is_custom:
            self.validate_custom_code()
        super().save(*args, **kwargs)
    
    def generate_short_code(self):
        chars = string.ascii_letters + string.digits
        while True:
            code = ''.join(random.choice(chars) for _ in range(6))
            if not URL.objects.filter(short_code=code).exists():
                return code
    
    def validate_custom_code(self):
        if not re.match(r'^[a-zA-Z0-9_-]+$', self.short_code):
            raise ValidationError('Custom code can only contain letters, numbers, hyphens, and underscores')
        if len(self.short_code) < 3 or len(self.short_code) > 50:
            raise ValidationError('Custom code must be between 3 and 50 characters')
        if self.short_code.lower() in ['admin', 'api', 'shorten', 'www']:
            raise ValidationError('This custom code is reserved')
    
    def __str__(self):
        return f"{self.short_code} -> {self.original_url}"