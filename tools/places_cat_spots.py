"""
SAVE AS: places_cat_spots.py   LOCATION: C:/MarvelApps/triphub/tools/places_cat_spots.py
A spot on the map for the attractions whose page had none, or whose page was really about something else (WRONG). One question each to
OpenStreetMap's own place search, two seconds apart, once; every answer is printed so a person can check it. Writes cat_ll.json.
RUN: python -u places_cat_spots.py       (again = only what's missing;  Q = other words to search with)
"""
import json, os, re, time, urllib.parse
from places_lookup_lib import raw, HERE as H
J = lambda f, d=None: json.load(open(os.path.join(H, f), encoding="utf-8")) if os.path.exists(os.path.join(H, f)) else d
src = open(os.path.join(H, "places_build.py"), encoding="utf-8").read(); BOX = {k: tuple(map(float, v.split("/"))) for k, v in (x.split("=") for x in re.search(r'in "(AL=[^"]+)"\.split', src)[1].split())}
D, P, LL = J("cat_found.json"), J("cat_plan.json"), J("cat_ll.json", {}); NAME = {s["code"]: s["name"] for s in J("TripHub_Attraction_Catalog.json")["states"]}
inb = lambda st, a, o: a is not None and BOX[st][0] <= a <= BOX[st][1] and BOX[st][2] <= o <= BOX[st][3]
WRONG = [x.strip() for x in """AL Weeks Bay;AR Haw Creek;AR Scenic Highway 7;CO Glenwood Hot;CO Meow Wolf;FL Sanibel;GA Minnehaha;AZ Musical;ID Sawtooth Scenic;KS Cowley;KY Big South;LA Grand Isle;LA Cameron;ME Ogunquit;
MD Great Falls;MD Annapolis;MA Race Brook;MA Dr. Seuss;MN High Falls;MS Biloxi;MO Grand Falls;NE Fort Falls;NE Snake River Falls;NE Pony;NV Hunter;NH Glen Ellis;NH Fort Const;NH Robert;NM Meow;NM Albuquerque Int;NC Triple;
NC Battleship;OH Brandywine;OH Cedar Falls;OH Lake Erie Coastal;OR Fort Vancouver;OR Fort Clatsop;PA Cucumber;RI Blackstone;AL Dauphin;IA Iowa 80;DE Rehoboth;MA Aquinnah;OK Little;AL Cheaha Bald;HI Mauna;NE Pine Ridge;
SD Bridal;TN The Hermitage;TX Davis;UT Homestead;UT Bear Lake;VT Lake Champlain;VA Virginia Safari;WA Klondike;WI Cave Point;WY Lower Falls;WY Teton Park;ID Mesa Falls;KS Little J""".replace("\n", "").split(";")]
wrong = lambda p: any(p["st"] == w[:2] and p["n"].startswith(w[3:]) for w in WRONG)
Q = {"GA Minnehaha Falls": "Minnehaha Falls, Rabun County, Georgia", "IN Cataract Falls": "Lieber State Recreation Area, Cataract, Indiana"}
REDO = {x.split("=")[0].strip(): x.split("=")[1].strip() for x in """al-high-falls-park=Grove Oak, Alabama;al-cheaha-bald-rock-overlook=Bald Rock, Clay County, Alabama;al-dauphin-island-beaches=Dauphin Island, Mobile County, Alabama
ar-arkansas-grand-canyon-overlook=Cliff House Inn, Jasper, Arkansas;ar-scenic-highway-7=Sand Gap, Arkansas;ak-alaska-railroad=411 West 1st Avenue, Anchorage, Alaska;co-glenwood-hot-springs-pool=Glenwood Hot Springs, Colorado
ct-litchfield-hills=Litchfield, Connecticut;ct-connecticut-route-169=Woodstock, Connecticut;de-delaware-bayshore-byway=Leipsic, Delaware;de-rehoboth-beach-boardwalk=Funland, Rehoboth Beach;fl-sanibel-lighthouse-beach-park=Sanibel Lighthouse, Florida
fl-walt-disney-world=Magic Kingdom, Florida;hi-koke-e-state-park=Kokee Natural History Museum, Hawaii;hi-puu-ualakaa-state-wayside=Puʻu ʻUalakaʻa, Honolulu;hi-hawaii-tropical-bioreserve-and-garden=Hawaii Tropical Botanical Garden
id-sawtooth-scenic-byway=Galena Summit, Idaho;il-route-66-hall-of-fame-museum=110 West Howard Street, Pontiac, Illinois;in-ohio-river-scenic-byway=Madison, Jefferson County, Indiana;ia-dunning-s-spring-park=Dunnings Spring Park, Decorah
ia-loess-hills-national-scenic-byway=Moorhead, Iowa;ia-iowa-80-trucking-museum=505 Sterling Drive, Walcott, Iowa;ks-chase-lake-falls=Chase State Fishing Lake, Kansas;ks-flint-hills-national-scenic-byway=Council Grove, Kansas;ks-gypsum-hills-scenic-byway=Medicine Lodge, Kansas
ky-big-south-fork-scenic-area=Blue Heron, McCreary County, Kentucky;la-lake-pontchartrain-waterfront=Mandeville Lakefront, Mandeville, Louisiana
la-cameron-creole-nature-trail=Holly Beach, Louisiana;la-bayou-teche-scenic-byway=Breaux Bridge, Louisiana;la-tabasco-factory-tour=Tabasco, Avery Island, Louisiana;la-sci-port-discovery-center=820 Clyde Fant Parkway, Shreveport, Louisiana
me-ogunquit-marginal-way=Marginal Way, Ogunquit;md-great-falls-tavern-area-c-o-canal=11710 MacArthur Boulevard, Potomac, Maryland;md-annapolis-city-dock=City Dock, Annapolis, Maryland;md-chesapeake-country-scenic-byway=Chestertown, Maryland
ma-race-brook-falls=864 South Undermountain Road, Sheffield, Massachusetts;ma-aquinnah-cliffs=Gay Head Light, Massachusetts;mi-tunnel-of-trees=Good Hart, Michigan;mn-north-shore-scenic-drive=Two Harbors, Minnesota;mn-high-falls-at-grand-portage-state-park=Grand Portage State Park, Minnesota
ms-gulf-coast-scenic-byway=Bay St. Louis, Mississippi;ms-biloxi-beach=Biloxi Lighthouse, Biloxi;ms-gulf-islands-national-seashore=Davis Bayou, Ocean Springs, Mississippi;mo-hickory-canyons-natural-area=Sprott Road, Ste. Genevieve County, Missouri;mo-katy-trail-state-park=Rocheport, Missouri
mt-montana-vortex=Hungry Horse, Montana;ne-fort-falls=Fort Niobrara National Wildlife Refuge, Nebraska;nv-hunter-creek-falls=Michael D Thompson Trailhead, Nevada;nh-artist-s-bluff=Artists Bluff, New Hampshire
nh-robert-frost-farm=122 Rockingham Road, Derry, New Hampshire;nj-buttermilk-falls=Buttermilk Falls, Walpack, New Jersey;nj-skylands-scenic-region=New Jersey Botanical Garden, Ringwood;nm-turquoise-trail-national-scenic-byway=Madrid, New Mexico
nm-enchanted-circle-scenic-byway=Eagle Nest, New Mexico;nm-albuquerque-international-balloon-museum=Balloon Museum, Albuquerque;nc-whitewater-falls=Upper Whitewater Falls, North Carolina;nc-international-civil-rights-center-and-museum=International Civil Rights Museum, Greensboro
nd-painted-canyon-overlook=Painted Canyon, North Dakota;nd-killdeer-mountain-four-bears-scenic-byway=Killdeer, North Dakota;nd-sheyenne-river-valley-national-scenic-byway=Valley City, North Dakota;oh-cedar-falls=Cedar Falls, Hocking County, Ohio
oh-hayden-falls=4326 Hayden Run Road, Columbus, Ohio;oh-lake-erie-coastal-ohio-trail=Marblehead Lighthouse, Ohio;or-fort-vancouver-national-historic-site-mcloughlin-house=McLoughlin House, Oregon City;or-fort-clatsop-at-lewis-and-clark-national-historical-park=Fort Clatsop, Clatsop County, Oregon
or-tillamook-creamery=4165 US 101, Tillamook, Oregon;pa-dingmans-falls=Dingmans Falls, Pennsylvania;ri-blackstone-river-state-park=Kelly House Museum, Lincoln, Rhode Island;ri-pawtuxet-river-waterfront=Pawtuxet Village, Rhode Island;sd-peter-norbeck-scenic-byway=Iron Mountain Road, Custer County, South Dakota
tn-foothills-parkway=Look Rock, Blount County, Tennessee;ut-scenic-byway-12=Escalante, Utah;va-skyline-drive=Dickey Ridge Visitor Center, Virginia;wi-door-county-coastal-byway=Ephraim, Wisconsin;wy-chief-joseph-scenic-byway=Dead Indian Pass, Wyoming;id-mesa-falls=Upper Mesa Falls, Idaho;ks-little-jerusalem-badlands-state-park=Little Jerusalem Badlands State Park, Kansas;sc-blue-ridge-escarpment-scenic-area=Sassafras Mountain, South Carolina;sd-badlands-loop-road=Ben Reifel Visitor Center, South Dakota;tx-davis-mountains-scenic-loop=McDonald Observatory, Texas;tx-santa-elena-canyon=Santa Elena Canyon Trail, Brewster County, Texas;tx-river-road-fm-170=Lajitas, Texas;wy-snowy-range-scenic-byway=Libby Flats, Wyoming;vt-scenic-route-100=Warren, Washington County, Vermont;wa-klondike-gold-rush-national-historical-park=319 2nd Avenue South, Seattle;wy-lower-falls-of-the-yellowstone=Canyon Village, Wyoming;ak-dalton-highway=Livengood, Alaska;ak-wrangell-st-elias-national-park=Copper Center, Alaska;ak-katmai-national-park=Brooks Camp, Alaska;vt-green-mountain-national-forest=Hapgood Pond, Vermont;tx-padre-island-national-seashore=Malaquite Visitor Center, Texas;ak-glacier-bay-national-park=Bartlett Cove, Alaska;ak-seward-highway=Beluga Point, Alaska;mn-boundary-waters-canoe-area-wilderness=Ely, Minnesota;pa-pine-creek-gorge=Leonard Harrison State Park, Pennsylvania;wi-chequamegon-nicolet-national-forest=Hayward, Wisconsin;wa-mount-st-helens-national-volcanic-monument=Mount St. Helens Visitor Center, Washington;ny-adirondack-park=Lake Placid, New York;co-pikes-peak=Pikes Peak Highway, Cascade, Colorado;ut-canyonlands-national-park=Island in the Sky Visitor Center, Utah;az-petrified-forest-national-park=Painted Desert Visitor Center, Arizona""".replace("\n", ";").split(";")}
if __name__ == "__main__":
    for i, p in P.items():
        f = D.get(i)
        if not f or (i in LL and not (i in REDO and (LL[i] or [0] * 5)[4:] != [REDO[i]])): continue
        if inb(p["st"], f.get("lat"), f.get("lon")) and not wrong(p) and i not in REDO: continue
        hit = None; s = NAME[p["st"]]; n = re.sub(r" (at|of) .*| trail$| overlook.*| waterfall$| scenic area$", "", p["n"])
        for q in [REDO[i]] if i in REDO else [Q.get(p["st"] + " " + p["n"]) or f'{p["n"]}, {p["t"]}, {s}', f'{p["n"]}, {s}', f'{n}, {s}']:
            time.sleep(2); r = json.loads(raw("https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "json", "limit": 3, "countrycodes": "us"})))
            r = [x for x in r if inb(p["st"], float(x["lat"]), float(x["lon"]))]
            if r: hit = r[0]; break
        LL[i] = [round(float(hit["lat"]), 5), round(float(hit["lon"]), 5), hit["type"], hit["display_name"][:110]] + ([REDO[i]] if i in REDO else []) if hit else None
        print(p["st"], p["n"], "|", p["t"], "->", (LL[i][2] + ": " + LL[i][3]) if hit else "NOTHING", flush=True)
        json.dump(LL, open(os.path.join(H, "cat_ll.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
