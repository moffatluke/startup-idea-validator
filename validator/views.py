from django.shortcuts import render
from .forms import IdeaForm
from openai import OpenAI
from django.conf import settings
import re

def form_view(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST)  # bind the submitted data to the form
        if form.is_valid():
            # grab the cleaned (validated) values
            idea_name = form.cleaned_data['idea_name']
            description = form.cleaned_data['description']
            target_market = form.cleaned_data['target_market']
            problem = form.cleaned_data['problem']

            # call the AI
            analysis = call_nvidia_api(idea_name, description, target_market, problem)

            # parse the response into sections
            sections = parse_response(analysis)

        return render(request, 'validator/results.html', {
            'idea_name': idea_name,
            'sections': sections,
            'raw_analysis': analysis,  # add this line
        })          
    else:
        form = IdeaForm()  # blank form for GET

    return render(request, 'validator/form.html', {'form': form})



# -------------------- NVIDIA CALL -------------------

def call_nvidia_api(idea_name, description, target_market, problem):
    client = OpenAI(
        base_url="https://integrate.api.nvidia.com/v1",
        api_key=settings.NVIDIA_API_KEY
    )

    prompt = f"""You are a startup idea analyst. Only analyze legitimate business ideas.
If the input is gibberish, nonsensical, or not a real startup idea, respond with:
**Problem Validation:** This does not appear to be a valid startup idea.
**Market Assessment:** N/A
**Potential Competitors:** N/A
**Key Risks:** N/A
**Go/No-Go Recommendation:** No-Go — please submit a real startup idea.

Otherwise, analyze this idea:

Idea Name: {idea_name}
Description: {description}
Target Market: {target_market}
Problem Being Solved: {problem}

Provide your analysis in exactly this format:
**Problem Validation:** [your analysis]
**Market Assessment:** [your analysis]
**Potential Competitors:** [your analysis]
**Key Risks:** [your analysis]
**Go/No-Go Recommendation:** [your recommendation]"""

    response = client.chat.completions.create(
        model="meta/llama-3.1-8b-instruct",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content






# ----------------PARSE THE RESPONSE ----------------------------

def parse_response(text):
    sections = {}
    labels = [
        "Problem Validation",
        "Market Assessment",
        "Potential Competitors",
        "Key Risks",
        "Go/No-Go Recommendation",
    ]

    for i, label in enumerate(labels):
        # find the start of this section
        pattern = rf"\*\*{label}:\*\*\s*(.*)"
        match = re.search(pattern, text, re.DOTALL)
        if match:
            # cut off at the next section header. DoN't NeEd iT!
            next_header = rf"\*\*{labels[i+1]}:" if i + 1 < len(labels) else None
            content = match.group(1)
            if next_header:
                cut = re.search(next_header, content)
                if cut:
                    content = content[:cut.start()]
            sections[label] = content.strip()

    return sections



def save_view(request):
    # placeholder — will be implemented in Hour 6
    return render(request, 'validator/form.html', {'form': IdeaForm()})