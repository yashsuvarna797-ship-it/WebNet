from django.contrib.gis.geoip2 import GeoIP2
from django.conf import settings
import geoip2.errors as geoip2_errors
import ipaddress

def get_country(ip_address):
    if ip_address:
        ip = ipaddress.ip_address(ip_address)
        if ip.is_global: 
            try:
                g = GeoIP2(
                    path=settings.GEOIP_PATH,
                    country="dbip-country-lite-2026-12.mmdb"
                )
                return g.country(ip_address)['country_name']

            except geoip2_errors.AddressNotFoundError:
                return None