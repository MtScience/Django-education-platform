from django.db import models as mds
from django.contrib.auth.models import User
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from django.template.loader import render_to_string

from .fields import OrderField


class Subject(mds.Model):
    title = mds.CharField(max_length=200)
    slug = mds.SlugField(max_length=200, unique=True)

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title


class Course(mds.Model):
    owner = mds.ForeignKey(User, related_name='courses_related', on_delete=mds.CASCADE)
    subject = mds.ForeignKey(Subject, related_name='courses', on_delete=mds.CASCADE)
    students = mds.ManyToManyField(User, related_name='courses_joined', blank=True)

    title = mds.CharField(max_length=200)
    slug = mds.SlugField(max_length=200, unique=True)
    overview = mds.TextField()

    created = mds.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return self.title


class Module(mds.Model):
    course = mds.ForeignKey(Course, related_name='modules', on_delete=mds.CASCADE)

    title = mds.CharField(max_length=200)
    description = mds.TextField(blank=True)

    order = OrderField(blank=True, for_fields=['course'])

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'{self.order}. {self.title}'


class ItemBase(mds.Model):
    owner = mds.ForeignKey(User, related_name='%(class)s_related', on_delete=mds.CASCADE)

    title = mds.CharField(max_length=200)

    created = mds.DateTimeField(auto_now_add=True)
    updated = mds.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

    def render(self):
        return render_to_string(f'courses/content/{self._meta.model_name}.html',
                                {'item': self})

    def __str__(self):
        return self.title


class Text(ItemBase):
    content = mds.TextField()


class File(ItemBase):
    file = mds.FileField(upload_to='files')


class Image(ItemBase):
    file = mds.FileField(upload_to='images')


class Video(ItemBase):
    url = mds.URLField()


class Content(mds.Model):
    module = mds.ForeignKey(Module, related_name='contents', on_delete=mds.CASCADE)
    content_type = mds.ForeignKey(ContentType,
                                  on_delete=mds.CASCADE,
                                  limit_choices_to={'model__in': ('text', 'video', 'image', 'file')})

    object_id = mds.PositiveIntegerField()
    item = GenericForeignKey('content_type', 'object_id')

    order = OrderField(blank=True, for_fields=['module'])

    class Meta:
        ordering = ['order']
