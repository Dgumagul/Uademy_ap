from django.contrib import admin
from .models import UserProfile, Category, SubCategory, Course, Lesson, Assignment, Exam, Question, Certificate,Review
from modeltranslation.admin import TranslationAdmin

admin.site.register(UserProfile)
admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(Assignment)
admin.site.register(Review)
admin.site.register(Exam)
admin.site.register(Question)
admin.site.register(Certificate)



