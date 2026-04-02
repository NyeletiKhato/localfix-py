from django.shortcuts import render

def track_issue(request):
    return render(request, 'tracking/track_issue.html')
