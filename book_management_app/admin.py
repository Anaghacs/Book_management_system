from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Category, Book, Purchase

# -------------------------
# Custom User Admin
# -------------------------
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')
    search_fields = ('username', 'email', 'first_name', 'last_name')

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Permissions', {'fields': ('role', 'is_staff', 'is_active', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

# -------------------------
# Category Admin
# -------------------------
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    list_filter = ('name',)
    search_fields = ('name',)

# -------------------------
# Book Admin
# -------------------------
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'available_copies')
    list_filter = ('category',)
    search_fields = ('title', 'author')

# -------------------------
# Purchase Admin
# -------------------------
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'start_date', 'end_date', 'delivered', 'warning_sent')
    list_filter = ('delivered', 'warning_sent', 'start_date', 'end_date')
    search_fields = ('user__username', 'book__title')
    readonly_fields = ('start_date', 'end_date')
    list_editable = ('delivered',)

# -------------------------
# Register models
# -------------------------
admin.site.register(User, UserAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Book, BookAdmin)
admin.site.register(Purchase, PurchaseAdmin)
