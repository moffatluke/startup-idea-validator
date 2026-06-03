from django import forms 

class IdeaForm(forms.Form):
    idea_name = forms.CharField(
        min_length = 3, # lowest character amount
        max_length = 100, # max lengther
        label = "Idea Name" # title
    )

    description = forms.CharField(
        min_length = 20,
        max_length = 1000,
        label = "Description",
        widget = forms.Textarea(attrs={'rows': 3})  # compact for modal
    )

    target_market = forms.CharField(
        min_length = 5,
        max_length = 200,
        label = 'Target Market'
    )
    problem = forms.CharField(
        min_length = 10,
        max_length = 500,
        label = "Problem Being Solved",
        widget = forms.Textarea(attrs={'rows': 3})  # compact for modal
    )

    # called automatically by Django after field validation — rejects gibberish
    def clean_description(self):
        data = self.cleaned_data['description']
        words = set(data.lower().split())
        if len(words) < 5:
            raise forms.ValidationError("Please describe your idea in more detail.")
        return data