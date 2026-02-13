from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)
    done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        status = "✅" if self.done else "❌"
        return f"{status} {self.title}"
    
    def mark_done(self):
        self.done = True
        self.save()