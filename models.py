from django.db import models
from django.urls import reverse

class Contact(models.Model):
    # Обязательные поля
    last_name = models.CharField(max_length=100, verbose_name='Фамилия')
    first_name = models.CharField(max_length=100, verbose_name='Имя')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    email = models.EmailField(verbose_name='E-mail')
    birth_date = models.DateField(verbose_name='Дата рождения')
    
    # Необязательные поля
    middle_name = models.CharField(
        max_length=100, 
        blank=True, 
        null=True, 
        verbose_name='Отчество'
    )
    photo = models.ImageField(
        upload_to='contacts/photos/',
        blank=True,
        null=True,
        verbose_name='Фото'
    )
    
    # Автоматические поля
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    
    class Meta:
        verbose_name = 'Контакт'
        verbose_name_plural = 'Контакты'
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        if self.middle_name:
            return f"{self.last_name} {self.first_name} {self.middle_name}"
        return f"{self.last_name} {self.first_name}"
    
    def get_absolute_url(self):
        return reverse('contact_detail', kwargs={'pk': self.pk})