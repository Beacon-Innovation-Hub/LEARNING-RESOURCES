from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_safe, require_http_methods
from .forms import CourseForm
from .services import published_courses

@require_safe
def health(request):
    return HttpResponse("Learning service ready", content_type="text/plain")

@require_safe
def course_list(request):
    return render(request, "catalog/course_list.html", {"courses": published_courses()})

@require_safe
def course_detail(request, code):
    course = get_object_or_404(published_courses(), code=code)
    return render(request, "catalog/course_detail.html", {"course": course})

@staff_member_required
@require_http_methods(["GET", "POST"])
def course_create(request):
    form = CourseForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()  # New course remains unpublished until explicitly published.
        return redirect("catalog:course_list")
    return render(request, "catalog/course_form.html", {"form": form})
