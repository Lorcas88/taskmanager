from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.views.generic import ListView

class RoleRequiredMixin(LoginRequiredMixin):
    allowed_roles = []

    def dispatch(self, request, *args, **kwargs):
        # LoginRequiredMixin redirects to login
        if not request.user.is_authenticated:
            return super().dispatch(request, *args, **kwargs)

        # Shows 403 error
        if not self._has_role(request.user):
            raise PermissionDenied

        return super().dispatch(request, *args, **kwargs)

    def _has_role(self, user):
        if not self.allowed_roles:
            return True  # Sin restricción definida, permite pasar
        return user.role in self.allowed_roles
