from django.db import models

# Create your models here.
class PublisedModel(models.Model):
    is_pudlished=models.BooleanField(
        default=True, 
        verbose_name='Опубликовано',
        help_text='Снимите галочку, чтобы скрыть публикацию.'
    )

    class Meta:
        abstract = True