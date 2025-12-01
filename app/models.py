from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from pytube import YouTube

#========= CATEGORY ==========

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

#========= SUBJECT ==========

class Subject(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='subjects/')

    def __str__(self):
        return self.title

    @property
    def course_count(self):
        return self.courses.count()

    
#========= TEACHER ==========
class Teacher(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField(null=True, blank=True)
    profession = models.CharField(max_length=200, default='Programmer')
    image = models.ImageField(upload_to='teachers/')

    def __str__(self):
        return self.full_name


#========= COURSE ==========

class Course(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='courses')
    title = models.CharField(max_length=255)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, related_name='courses')
    description = models.TextField()
    image = models.ImageField(upload_to='courses/')
    student_count = models.PositiveIntegerField(null=True, blank=True)
    duration = models.CharField(max_length=50, default='1h 30m')
    module_count = models.PositiveIntegerField(default=0)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.title




#========= MODULE ==========

class Module(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='modules')
    title = models.CharField(max_length=255)
    rating = models.FloatField(default=0)
    time_length = models.CharField(max_length=255)
    order = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.course.title} - {self.title}"
    



#========= TOPIC ==========

class Topic(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='topics')
    title = models.CharField(max_length=255)
    video_url = models.URLField(blank=True, null=True)
    content = models.TextField(blank=True, null=True)
    order = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.module.title} - {self.title}" 
    





# ======== CONTENT MODELS =========

class TextContent(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='text_contents')
    text = models.TextField()

    def __str__(self):
        return self.text[:50]



class VideoContent(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='video_contents')
    url = models.URLField()
    duration = models.CharField(max_length=255, blank=True)

    def save(self, *args, **kwargs):
        if self.url and not self.duration:
            try:
                yt = YouTube(self.url)
                seconds = yt.length
                minutes, sec = divmod(seconds, 60)
                hours, minutes = divmod(minutes, 60)
                if hours:
                    self.duration = f"{hours}h {minutes}m {sec}s"
                else:
                    self.duration = f"{minutes}m {sec}s"
            except:
                self.duration = "Unknown"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.url




class ImageContent(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='image_contents')
    image = models.ImageField(upload_to='topics_images/')

    def __str__(self):
        return str(self.image)


class FileContent(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='file_contents')
    file = models.FileField(upload_to='topic_files/')

    def __str__(self):
        return str(self.file)



class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    comment = models.TextField()
    image = models.ImageField(upload_to='testimonials/')

    def __str__(self):
        return self.name

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    excerpt = models.TextField()
    content = models.TextField()
    image = models.ImageField(upload_to='blog/')

    def __str__(self):
        return self.title
