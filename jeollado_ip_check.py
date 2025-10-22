import geoip2.database

JEOLLADO = {"29", "45", "46"}
_geoip = None

def load(location):
    global _geoip
    _geoip = geoip2.database.Reader(location)
def check(ip):
    city = _geoip.city(ip)
    if len(city.subdivisions) == 0: return False
    return city.country.iso_code == "KR" and city.subdivisions[0].iso_code in JEOLLADO