import requests

# URL from the user's previous results
url = 'https://www.spareroom.co.uk/flatshare/flatshare_detail.pl?flatshare_id=4291829&search_id=1396006348&city_id=&flatshare_type=offered&search_results=%2Fflatshare%2F%3Foffset%3D0%26search_id%3D1396006348%26sort_by%3Ddays_since_placed%26mode%3Dlist&featured=1&?listing_click=1'

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36'
}
response = requests.get(url, headers=headers)

with open('debug_listing.html', 'w') as f:
    f.write(response.text)

print('Saved debug_listing.html')
