import folium
from folium.plugins import MousePosition
from folium.features import DivIcon
from math import sin, cos, sqrt, atan2, radians

# Charger les données
spacex_df = pd.read_csv("https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_geo.csv")

# Sélection d'un site (ex : CCAFS SLC-40)
launch_site = spacex_df[spacex_df['Launch Site'] == 'CCAFS SLC 40'].iloc[0]
launch_lat = launch_site['Lat']
launch_lon = launch_site['Long']

# Création de la carte centrée sur le site
site_map = folium.Map(location=[launch_lat, launch_lon], zoom_start=10)

# Ajout du marqueur du site
folium.Marker(
    [launch_lat, launch_lon],
    popup="Launch Site: CCAFS SLC-40",
    icon=folium.Icon(color='red', icon='rocket', prefix='fa')
).add_to(site_map)

# Ajout de MousePosition (coordonnées dynamiques)
formatter = "function(num) {return L.Util.formatNum(num, 5);};"
mouse_position = MousePosition(
    position='topright',
    separator=' Long: ',
    empty_string='NaN',
    lng_first=False,
    num_digits=20,
    prefix='Lat:',
    lat_formatter=formatter,
    lng_formatter=formatter,
)
site_map.add_child(mouse_position)

# --- Ajout du point de la côte la plus proche (tu peux adapter selon ton choix après zoom)
# Exemple : coordonnées proches de la côte
coast_lat = 28.56367
coast_lon = -80.57163

# Fonction de calcul de distance
def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6373.0  # rayon terrestre
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat/2)**2 + cos(lat1)*cos(lat2)*sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c

# Calcul de la distance
distance_coastline = calculate_distance(launch_lat, launch_lon, coast_lat, coast_lon)

# Marqueur sur la côte
folium.Marker(
    [coast_lat, coast_lon],
    popup="Closest Coastline",
    icon=folium.Icon(color='blue')
).add_to(site_map)

# Affichage de la distance
folium.Marker(
    [coast_lat, coast_lon],
    icon=DivIcon(
        icon_size=(150, 36),
        icon_anchor=(0, 0),
        html='<div style="font-size: 12px; color:#d35400;"><b>{:.2f} KM</b></div>'.format(distance_coastline)
    )
).add_to(site_map)

site_map

