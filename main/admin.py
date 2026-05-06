from django.contrib import admin
from .models import Category, Ad, BookMark, Organization, Author, Comment

admin.site.site_header = "ElonUz"
admin.site.site_title = "ElonUz"
admin.site.login_template = "admin/login.html"
admin.site.logout_template = "admin/logout.html"



admin.site.register(Category)
admin.site.register(Ad)
admin.site.register(BookMark)
admin.site.register(Organization)
admin.site.register(Author)
admin.site.register(Comment)