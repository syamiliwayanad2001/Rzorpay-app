from django.db import models

# Create your models here.

class apply_table(models.Model):
  full_name = models.CharField(max_length=50)
  email_address = models.EmailField()
  phone_number = models.IntegerField()
  gender = models.CharField(max_length=8)
  date_of_birth = models.IntegerField(phone_number)
  resume_upload = models.FileField(gender)
  

  def __str__(self):
    return self.name
  
  
  