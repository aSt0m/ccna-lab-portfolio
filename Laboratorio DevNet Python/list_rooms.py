import requests

apiUrl = 'https://webexapis.com/v1/rooms'
access_token = 'OGMxMjEwMzQtZjhjZS00NWNhLTliNDgtZGEwYWRjODA0MjgyNmVhZWIzYjEtZWFk_P0A1_9027be2b-7520-4f9f-bda7-bd1a18172e70'

httpHeaders = { 'Content-Type': 'application/json', 'Authorization': 'Bearer ' + access_token }
queryParams = { 'sortBy': 'lastactivity', 'max': '2' }

response = requests.get( url = apiUrl, headers = httpHeaders, params = queryParams )

print( response.status_code )
print( response.text )
print( "final de la ejecución" )