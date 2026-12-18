from django.views import generic


class HomeTemplate(generic.TemplateView):
    template_name = "home/home.html"
