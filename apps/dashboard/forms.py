from django import forms

from .models import FieldOfStudy


class FieldOfStudyForm(forms.ModelForm):
    icon_type = forms.ChoiceField(
        choices=[
            ('default', 'Выбрать из стандартных'),
            ('custom', 'Загрузить свою иконку'),
        ]
    )

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    class Meta:
        model = FieldOfStudy
        fields = [
            'title',
            'description',
            'image_user',
            'image_icon',
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'id': 'subject-name',
                'placeholder': 'Например, Python, Django, Frontend',
            }),
            'description': forms.Textarea(attrs={
                'id': 'subject-description',
                'placeholder': (
                    'Расскажи, чему хочешь научиться '
                    'и какие цели у этого направления'
                ),
                'maxlength': 300,
            }),
            'image_user': forms.FileInput(attrs={
                'id': 'subject-icon',
                'accept': '.png,.jpg,.jpeg,.svg',
            }),
        }

    def clean(self):
        cleaned_data = super().clean()

        title = cleaned_data.get('title')

        if title:
            title = title.strip()
            cleaned_data['title'] = title

            existing_titles = FieldOfStudy.objects.filter(
                user=self.user,
            ).values_list('title', flat=True)

            if self.user and any(
                    existing.strip().casefold() == title.casefold()
                    for existing in existing_titles
            ):
                self.add_error('title', 'Такое направление уже есть.')


        icon_type = cleaned_data.get('icon_type')
        image_icon = cleaned_data.get('image_icon')
        image_user = cleaned_data.get('image_user')

        if icon_type == 'default':
            if not image_icon:
                self.add_error(
                    'image_icon',
                    'Выбери стандартную иконку.',
                )
            if image_user:
                self.add_error(
                    'image_user',
                    'Убери загруженный файл или выбери загрузку своей иконки.',
                )

        elif icon_type == 'custom':
            if not image_user:
                self.add_error(
                    'image_user',
                    'Загрузи свою иконку.',
                )
            if image_icon:
                self.add_error(
                    'image_icon',
                    'Сними выбор стандартной иконки.',
                )

        return cleaned_data