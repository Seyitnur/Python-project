"""
URL configuration for electronic_shop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from main import views as m_views
from admin_panel import views as a_views
from categories import views as c_views
from products import views as p_views
from sliders import views as s_views
from carts import views as car_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', m_views.index),
    path('shop/<int:i>/', m_views.shop),
    path('product/<int:i>/', m_views.product),
    path('contact/', m_views.contact),
    path('send_message/', m_views.send_message),
    path('search_product/', m_views.search_product),

    path('cart/', m_views.cart),
    path('checkout/', m_views.checkout),
    path('profile/', m_views.profile),
    path('update_profile/<int:i>/', m_views.update_profile),
    path('add_to_cart/<int:i>/', m_views.add_to_cart),
    path('remove_from_cart/<int:i>/', m_views.remove_from_cart),
    path('clear_cart/', m_views.clear_cart),
    path('checkout_order/', m_views.checkout_order),

    path('login/', m_views.login_u),
    path('register/', m_views.register),
    path('login_user/', m_views.login_user),
    path('register_user/', m_views.register_user),
    path('logout_user/', m_views.logout_user),

    path('admin_panel/', a_views.index),
    path('admin_panel/login/', a_views.login_u),
    path('admin_panel/register/', a_views.register),
    path('admin_panel/login_user/', a_views.login_user),
    path('admin_panel/register_user/', a_views.register_user),
    path('admin_panel/logout_user/', a_views.logout_user),

    path('admin_panel/list_category/', c_views.list_category),
    path('admin_panel/add_category/', c_views.add_category),
    path('admin_panel/save_category/', c_views.save_category),
    path('admin_panel/edit_category/<int:i>/', c_views.edit_category),
    path('admin_panel/update_category/<int:i>/', c_views.update_category),
    path('admin_panel/delete_category/<int:i>/', c_views.delete_category),

    path('admin_panel/list_subcategory/', c_views.list_subcategory),
    path('admin_panel/add_subcategory/', c_views.add_subcategory),
    path('admin_panel/save_subcategory/', c_views.save_subcategory),
    path('admin_panel/edit_subcategory/<int:i>/', c_views.edit_subcategory),
    path('admin_panel/update_subcategory/<int:i>/', c_views.update_subcategory),
    path('admin_panel/delete_subcategory/<int:i>/', c_views.delete_subcategory),

    path('admin_panel/list_product/', p_views.list_product),
    path('admin_panel/add_product/', p_views.add_product),
    path('admin_panel/save_product/', p_views.save_product),
    path('admin_panel/edit_product/<int:i>/', p_views.edit_product),
    path('admin_panel/update_product/<int:i>/', p_views.update_product),
    path('admin_panel/delete_product/<int:i>/', p_views.delete_product),

    path('admin_panel/list_slider/', s_views.list_slider),
    path('admin_panel/add_slider/', s_views.add_slider),
    path('admin_panel/save_slider/', s_views.save_slider),
    path('admin_panel/edit_slider/<int:i>/', s_views.edit_slider),
    path('admin_panel/update_slider/<int:i>/', s_views.update_slider),
    path('admin_panel/delete_slider/<int:i>/', s_views.delete_slider),

    path('admin_panel/list_collection/', s_views.list_collection),
    path('admin_panel/add_collection/', s_views.add_collection),
    path('admin_panel/save_collection/', s_views.save_collection),
    path('admin_panel/edit_collection/<int:i>/', s_views.edit_collection),
    path('admin_panel/update_collection/<int:i>/', s_views.update_collection),
    path('admin_panel/delete_collection/<int:i>/', s_views.delete_collection),

    path('admin_panel/list_order/', car_views.list_order),
    path('admin_panel/info_order/<int:i>/', car_views.info_order),
    path('admin_panel/save_order_status/<int:i>/', car_views.save_order_status),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)