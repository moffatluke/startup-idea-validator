from django.shortcuts import render, redirect, get_object_or_404
from .forms import IdeaForm
from .models import Analysis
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

            # call the AI — wrapped so an API failure shows a friendly message
            # instead of crashing the page with a 500 error
            try:
                analysis = call_nvidia_api(idea_name, description, target_market, problem)
            except Exception:
                return render(request, 'validator/form.html', {
                    'form': form,
                    'api_error': "Sorry — the AI service is unavailable right now. Please try again in a moment.",
                })

            # parse the response into sections
            sections = parse_response(analysis)

            return render(request, 'validator/results.html', {
                'idea_name': idea_name,
                'description': description,
                'target_market': target_market,
                'problem': problem,
                'sections': sections,
                'raw_analysis': analysis,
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
    if request.method == 'POST':
        # pull each value out of the submitted form data
        Analysis.objects.create(
            idea_name=request.POST.get('idea_name'),
            description=request.POST.get('description'),
            target_market=request.POST.get('target_market'),
            problem=request.POST.get('problem'),
            ai_response=request.POST.get('ai_response'),
        )
        # Post/Redirect/Get — send the browser to a fresh GET so refresh
        # won't re-submit and create a duplicate row. Landing on /history/
        # means the user immediately sees their freshly-saved analysis.
        return redirect('history')

    # if someone hits /save/ directly with a GET, just bounce them to the form
    return redirect('form')


# -------------------- HISTORY --------------------

def history_view(request):
    """Public list of every saved analysis, newest first."""
    analyses = Analysis.objects.all().order_by('-created_at')
    return render(request, 'validator/history.html', {'analyses': analyses})


def history_detail_view(request, pk):
    """Re-open one saved analysis by its primary key (id)."""
    # get_object_or_404 fetches the row, or returns a 404 page if the id
    # doesn't exist — safer than a bare .get() which would crash.
    analysis = get_object_or_404(Analysis, pk=pk)
    # the raw AI text is stored as-is, so re-parse it into the 5 cards at render time
    sections = parse_response(analysis.ai_response)
    return render(request, 'validator/history_detail.html', {
        'analysis': analysis,
        'sections': sections,
    })