"""SAVE AS: places_text50.py   LOCATION: C:/MarvelApps/triphub/tools/places_text50.py
The sights from Scott's own 50-state list (12/13/2026), in our own words. Same shape as places_text.py, but a website of "" means: use the one found.
A name on his list that is a whole region stands here as one spot you can drive to (Outer Banks = Cape Hatteras Lighthouse, and so on).
(id, page in places_list.txt, name, town, words, website)   nps:xxxx = https://www.nps.gov/xxxx/index.htm ; "-" = none, so the app offers Google Maps"""
_T = """
al-rocket-center|U.S. Space & Rocket Center|U.S. Space & Rocket Center|Huntsville|A real Saturn V moon rocket you can walk under, space capsules, and the home of Space Camp.|
al-gulf-shores|Gulf State Park|Gulf State Park|Gulf Shores|White sand on the Gulf, with bike trails, a lake and a fishing pier.|
al-little-river|Little River Canyon National Preserve|Little River Canyon|Fort Payne|A deep canyon cut on top of Lookout Mountain, with waterfalls and a rim drive full of overlooks.|nps:liri
fl-key-west|Key West|Key West|Key West|The end of the road in the Florida Keys: old wooden houses, bright sunsets and the marker for the southernmost point.|
fl-everglades|Everglades National Park|Everglades National Park|Homestead|A slow river of grass with alligators, wading birds and boardwalk trails. Winter and early spring are the best months.|nps:ever
ga-savannah|Savannah Historic District (Savannah, Georgia)|Savannah Historic District|Savannah|Shady squares, live oaks with Spanish moss, and old houses you can see on foot.|-
ga-aquarium|Georgia Aquarium|Georgia Aquarium|Atlanta|One of the biggest aquariums in the world, where whale sharks swim over your head.|
ga-helen|Helen, Georgia|Helen|Helen|A little mountain town made to look like a village in the Alps, with river tubing in summer.|
ky-mammoth-cave|Mammoth Cave National Park|Mammoth Cave|Mammoth Cave|The longest known cave on Earth. Rangers lead walks of every length, so book ahead.|nps:maca
ky-churchill-downs|Churchill Downs|Churchill Downs|Louisville|Home of the Kentucky Derby. The museum at the gate runs tours of the track.|
ky-bourbon-trail|Kentucky Bourbon Trail|Kentucky Bourbon Trail|Bardstown|Famous distilleries across the Bluegrass, many with tours. Pick a driver first.|
nc-biltmore|Biltmore Estate|Biltmore Estate|Asheville|A 250-room mountain mansion from 1895, with gardens and a winery.|
nc-hatteras|Cape Hatteras Light|Cape Hatteras Lighthouse|Buxton|The striped lighthouse on the Outer Banks, the tallest brick one in the country, beside miles of open beach.|nps:caha
nc-blue-ridge|Linn Cove Viaduct|Blue Ridge Parkway: Linn Cove Viaduct|Linville|The curving bridge along Grandfather Mountain, on one of the best drives in America. Check for road closings, above all in winter.|nps:blri
sc-rainbow-row|Rainbow Row|Rainbow Row and old Charleston|Charleston|Thirteen candy-colored houses from the 1700s, near the Battery and the harbor.|-
sc-myrtle-beach|Myrtle Beach, South Carolina|Myrtle Beach|Myrtle Beach|Wide sand, a long boardwalk and a giant wheel beside the ocean.|
sc-brookgreen|Brookgreen Gardens|Brookgreen Gardens|Murrells Inlet|A huge outdoor sculpture garden under old oak trees, with a small zoo of native animals.|
va-williamsburg|Colonial Williamsburg|Colonial Williamsburg|Williamsburg|A whole town from the 1700s, with people at work in the shops and houses.|
va-luray|Luray Caverns|Luray Caverns|Luray|Giant cave rooms, a still pool that works like a mirror, and an organ that plays the rocks.|
va-shenandoah|Shenandoah National Park|Shenandoah National Park|Luray|Skyline Drive runs 105 miles along the top of the Blue Ridge, with about 70 overlooks.|nps:shen
wv-new-river|New River Gorge Bridge|New River Gorge Bridge|Fayetteville|A huge steel arch 876 feet above the river, in a national park with rafting and cliff-top trails.|nps:neri
wv-harpers-ferry|Harpers Ferry National Historical Park|Harpers Ferry|Harpers Ferry|The old town where two rivers meet, and where John Brown made his raid in 1859.|nps:hafe
wv-blackwater|Blackwater Falls State Park|Blackwater Falls|Davis|A wide waterfall the color of tea, with steps down to a close look.|
il-chicago-river|Chicago River|Chicago River boat tour|Chicago|Ride a boat between the skyscrapers while a guide tells you who built them. Most tours run spring to fall.|-
il-starved-rock|Starved Rock State Park|Starved Rock State Park|Oglesby|Eighteen sandstone canyons, waterfalls after rain, and eagles in winter.|
il-chain-of-rocks|Chain of Rocks Bridge|Old Chain of Rocks Bridge|Madison|A mile-long Route 66 bridge over the Mississippi with a bend in the middle. It's for walking and bikes now.|-
in-speedway|Indianapolis Motor Speedway|Indianapolis Motor Speedway|Speedway|Home of the Indy 500. The museum inside the track has the winning cars.|
in-dunes|Indiana Dunes National Park|Indiana Dunes|Porter|Beaches and tall sand dunes on Lake Michigan, close to Chicago.|nps:indu
in-west-baden|West Baden Springs Hotel|West Baden Springs Hotel|West Baden Springs|A 1902 hotel built around a giant dome, next door to the French Lick resort.|
ia-field-of-dreams|Field of Dreams (Dyersville, Iowa)|Field of Dreams|Dyersville|The ball field from the movie, still there in the corn. Bring a glove.|
ia-river-museum|National Mississippi River Museum & Aquarium|Mississippi River Museum|Dubuque|River fish, otters and old boats, right on the Mississippi.|
ia-amana|Amana Colonies|Amana Colonies|Amana|Seven old German villages with bakeries, craft shops and big family-style meals.|
ks-monument-rocks|Monument Rocks (Kansas)|Monument Rocks|Oakley|Tall white chalk arches standing alone on the prairie. The land is private and the roads are dirt, so go in dry weather and leave no trace.|-
ks-cosmosphere|Cosmosphere|Cosmosphere|Hutchinson|A space museum in the middle of Kansas with the real Apollo 13 capsule.|
ks-tallgrass|Tallgrass Prairie National Preserve|Tallgrass Prairie|Strong City|Open hills of tall grass with a herd of bison, and an old stone ranch house.|nps:tapr
mi-mackinac|Mackinac Island|Mackinac Island|Mackinac Island|No cars, just horses, bikes and fudge shops. Take the ferry in the warm months.|
mi-pictured-rocks|Pictured Rocks National Lakeshore|Pictured Rocks|Munising|Colored cliffs, arches and beaches on Lake Superior. Boat tours run in the warm months.|nps:piro
mi-sleeping-bear|Sleeping Bear Dunes National Lakeshore|Sleeping Bear Dunes|Empire|Sand dunes hundreds of feet above Lake Michigan, and a short scenic drive to the overlooks.|nps:slbe
mn-mall|Mall of America|Mall of America|Bloomington|The biggest mall in the country, with a theme park and an aquarium inside.|
mn-split-rock|Split Rock Lighthouse|Split Rock Lighthouse|Two Harbors|A lighthouse on a cliff over Lake Superior, and one of the most photographed in the country.|
mn-voyageurs|Voyageurs National Park|Voyageurs National Park|International Falls|A park made mostly of water: boats, islands, and sometimes the northern lights.|nps:voya
ne-carhenge|Carhenge|Carhenge|Alliance|Stonehenge, but made of old cars painted gray, standing in a Nebraska field.|
ne-chimney-rock|Chimney Rock National Historic Site|Chimney Rock|Bayard|The tall rock spire that told wagon families they were on the right trail west.|
ne-zoo|Henry Doorly Zoo and Aquarium|Henry Doorly Zoo|Omaha|A top-rated zoo with an indoor desert under a giant dome and an indoor jungle.|
nd-roosevelt|Theodore Roosevelt National Park|Theodore Roosevelt National Park|Medora|Painted badlands with wild horses, bison and a scenic drive.|nps:thro
nd-enchanted-highway|Enchanted Highway|Enchanted Highway|Regent|Giant metal sculptures along 32 miles of country road, from a tin family to grasshoppers.|
nd-medora|Medora, North Dakota|Medora|Medora|A small Old West town at the door of the badlands, with an outdoor musical in summer.|
oh-rock-hall|Rock and Roll Hall of Fame|Rock & Roll Hall of Fame|Cleveland|Guitars, stage clothes and the stories behind the songs, in a glass pyramid on Lake Erie.|
oh-hocking-hills|Hocking Hills State Park|Hocking Hills|Logan|Deep green gorges, rock caves and waterfalls, with trails for most people.|
oh-cedar-point|Cedar Point|Cedar Point|Sandusky|A roller coaster park on a strip of land in Lake Erie. Open in the warm months and for Halloween.|
sd-rushmore|Mount Rushmore|Mount Rushmore|Keystone|Four presidents' faces, each 60 feet tall, carved into a granite mountain.|nps:moru
sd-badlands|Badlands National Park|Badlands National Park|Interior|Striped rock spires and grassland with bison and prairie dogs. The loop road is the star.|nps:badl
sd-custer|Custer State Park|Custer State Park|Custer|A big bison herd, begging burros, and narrow roads with rock tunnels.|
wi-dells|Dells of the Wisconsin River|Wisconsin Dells|Wisconsin Dells|Boat rides past sandstone cliffs, and a town full of water parks.|
wi-cana-island|Cana Island Light|Door County: Cana Island Lighthouse|Baileys Harbor|A white lighthouse you reach over a stone path through the lake, on Wisconsin's thumb of land.|
wi-harley|Harley-Davidson Museum|Harley-Davidson Museum|Milwaukee|More than a hundred years of motorcycles, all the way back to the first one.|
wi-house-on-rock|House on the Rock|The House on the Rock|Spring Green|A house on a rock tower, then room after room of odd collections and a giant indoor carousel.|
ct-mystic|Mystic Seaport Museum|Mystic Seaport|Mystic|A seaport village with tall ships, including the last wooden whaling ship in the world.|
ct-gillette|Gillette Castle State Park|Gillette Castle|East Haddam|A stone castle over the Connecticut River, built by an actor famous for playing Sherlock Holmes.|
ct-yale|Yale University|Yale University|New Haven|Walk the old stone campus and see its museums.|
me-acadia|Acadia National Park|Acadia National Park|Bar Harbor|Granite mountains that drop into the sea, and sunrise from Cadillac Mountain. Cars need a reservation for the summit in season.|nps:acad
me-portland-head|Portland Head Light|Portland Head Light|Cape Elizabeth|Maine's oldest lighthouse, on the rocks above crashing waves.|
me-bar-harbor|Bar Harbor, Maine|Bar Harbor|Bar Harbor|A seaside town of lobster, whale-watch boats and shops, right beside Acadia.|
ma-freedom-trail|Freedom Trail|Freedom Trail|Boston|Follow the red line on the sidewalk for 2.5 miles, past 16 spots from the American Revolution.|
ma-cape-cod|Cape Cod National Seashore|Cape Cod National Seashore|Eastham|Forty miles of wide ocean beach, dunes and lighthouses.|nps:caco
ma-salem|Salem Witch Museum|Salem|Salem|The town of the 1692 witch trials, with museums, old houses and a very busy October.|-
nh-mount-washington|Mount Washington Cog Railway|Mount Washington Cog Railway|Bretton Woods|A steep little train that has climbed the highest mountain in the Northeast since 1869.|
nh-kancamagus|Kancamagus Highway|Kancamagus Highway|Lincoln|A mountain road famous for fall color, with waterfalls and no gas stations, so fill up first.|-
nh-flume|Flume Gorge|Flume Gorge|Lincoln|A boardwalk through a narrow granite gorge with waterfalls. Open spring to fall.|
ri-breakers|The Breakers|The Breakers and the Newport mansions|Newport|The Vanderbilt family's 70-room summer home on the ocean, one of several you can tour.|
ri-cliff-walk|Cliff Walk|Cliff Walk|Newport|A free 3.5-mile path with the ocean on one side and mansions on the other. Parts are rough underfoot.|
ri-block-island|Block Island|Block Island|New Shoreham|A small island of bluffs, beaches and two lighthouses, a ferry ride from the mainland.|-
vt-stowe|Stowe, Vermont|Stowe|Stowe|A white-steeple mountain town: skiing in winter, color in fall, bike paths in summer.|
vt-quechee|Quechee Gorge|Quechee Gorge|Quechee|Look 165 feet down from the bridge, then walk the trail to the river.|
vt-ben-jerry|Ben & Jerry's|Ben & Jerry's Factory|Waterbury|Taste the ice cream where it's made, and visit the graveyard of retired flavors.|https://www.benjerry.com/waterbury
ny-niagara|Niagara Falls State Park|Niagara Falls|Niagara Falls|Stand at the rail above the falls, or ride the boat into the mist in the warm months.|
ny-times-square|Times Square|Times Square|New York|Giant bright signs and Broadway theaters. Best after dark.|
ny-lake-placid|Lake Placid, New York|Adirondacks: Lake Placid|Lake Placid|A lake town in the Adirondack Mountains that hosted two Winter Olympics.|
nj-atlantic-city|Atlantic City Boardwalk|Atlantic City Boardwalk|Atlantic City|The first boardwalk in the country, from 1870: beach, salt water taffy and a long stroll.|-
nj-cape-may|Cape May, New Jersey|Cape May|Cape May|A beach town full of bright Victorian houses, at the very tip of New Jersey.|
nj-grounds|Grounds For Sculpture|Grounds For Sculpture|Hamilton|A 42-acre park where you can walk right up to the art, and sometimes into it.|
nj-lucy|Lucy the Elephant|Lucy the Elephant|Margate City|A six-story elephant from 1881 that you can climb inside.|
pa-gettysburg|Gettysburg National Military Park|Gettysburg Battlefield|Gettysburg|The ground where the Civil War turned in July 1863. Drive it, or hire a guide to ride along.|nps:gett
pa-hershey|Hersheypark|Hersheypark|Hershey|Roller coasters in the town that chocolate built.|
pa-fallingwater|Fallingwater|Fallingwater|Mill Run|Frank Lloyd Wright's house built right over a waterfall. Tours fill up, so book ahead.|
de-rehoboth|Rehoboth Beach, Delaware|Rehoboth Beach|Rehoboth Beach|A mile of boardwalk with fries, taffy and a small ride park beside the ocean.|
de-henlopen|Cape Henlopen State Park|Cape Henlopen State Park|Lewes|Ocean beach, tall dunes, and a World War II watch tower you can climb.|
de-nemours|Nemours Estate|Nemours Estate|Wilmington|A du Pont family mansion with French-style gardens. It closes for part of the winter.|
md-assateague|Assateague Island National Seashore|Assateague Island|Berlin|Wild ponies on an ocean beach. Look, but keep well back.|nps:asis
md-inner-harbor|Inner Harbor|Baltimore Inner Harbor|Baltimore|Historic ships, the National Aquarium and a walk around the water.|-
md-ocean-city|Ocean City, Maryland|Ocean City Boardwalk|Ocean City|Nearly three miles of boardwalk beside a wide beach, with rides and fries.|
az-grand-canyon|Grand Canyon National Park|Grand Canyon|Grand Canyon Village|A mile deep and bigger than any photo. The South Rim is open all year.|nps:grca
az-antelope|Antelope Canyon|Antelope Canyon|Page|Narrow, glowing walls of orange rock. You can only go in with a guide, so book first.|-
az-sedona|Cathedral Rock|Sedona: Cathedral Rock|Sedona|The red rock towers you've seen in pictures, best near sunset.|-
az-thing|The Thing (roadside attraction)|The Thing|Dragoon|The desert billboards ask what it is. Pull off Interstate 10 and find out.|-
nm-white-sands|White Sands National Park|White Sands|Alamogordo|Miles of bright white dunes. Bring a sled and stay for sunset.|nps:whsa
nm-carlsbad|Carlsbad Caverns National Park|Carlsbad Caverns|Carlsbad|One of its cave rooms is bigger than six football fields. On summer evenings, a cloud of bats flies out.|nps:cave
nm-santa-fe|Santa Fe Plaza|Santa Fe Plaza|Santa Fe|The old center of town: adobe buildings, galleries, and jewelry sold by the artists who made it.|-
co-rocky-mountain|Rocky Mountain National Park|Rocky Mountain National Park|Estes Park|Trail Ridge Road climbs above 12,000 feet, with elk along the way. The high road closes in winter.|nps:romo
co-mesa-verde|Mesa Verde National Park|Mesa Verde|Mancos|Stone villages that people built under the cliffs about 800 years ago.|nps:meve
co-garden-gods|Garden of the Gods|Garden of the Gods|Colorado Springs|Giant red rock fins with Pikes Peak behind them, in a free city park.|
id-shoshone|Shoshone Falls|Shoshone Falls|Twin Falls|Taller than Niagara at 212 feet. Go in spring, when the water is high.|-
id-craters|Craters of the Moon National Monument and Preserve|Craters of the Moon|Arco|Black lava fields, cones and caves that look like another planet.|nps:crmo
id-coeur-dalene|Lake Coeur d'Alene|Lake Coeur d'Alene|Coeur d'Alene|A long blue mountain lake with a floating boardwalk, boats and beaches.|-
mt-glacier|Glacier National Park (U.S.)|Glacier National Park|West Glacier|Going-to-the-Sun Road crosses the mountains past lakes and cliffs. The high part is usually open from early summer to fall.|nps:glac
mt-flathead|Flathead Lake|Flathead Lake|Polson|A huge clear lake with cherry stands along the shore in summer.|-
mt-little-bighorn|Little Bighorn Battlefield National Monument|Little Bighorn Battlefield|Crow Agency|The hills where Lakota, Cheyenne and Arapaho fighters defeated Custer in 1876, told from both sides.|nps:libi
nv-strip|Las Vegas Strip|Las Vegas Strip|Las Vegas|Four miles of lights, fountains and shows. Walking it costs nothing.|-
nv-valley-of-fire|Valley of Fire State Park|Valley of Fire|Overton|Bright red rock waves and ancient carvings, an hour from Las Vegas. Too hot to hike in summer.|
nv-tahoe|Lake Tahoe–Nevada State Park|Lake Tahoe: Sand Harbor|Incline Village|Clear blue water, round boulders and a sandy beach, with snowy mountains behind.|
ut-zion|Zion National Park|Zion National Park|Springdale|Towering red cliffs, and a river you can walk in. A shuttle carries you up the canyon most of the year.|nps:zion
ut-bryce|Bryce Canyon National Park|Bryce Canyon|Bryce|Thousands of orange rock spires in a natural bowl. Sunrise is the time to be there.|nps:brca
ut-arches|Arches National Park|Arches National Park|Moab|More than 2,000 stone arches, with Delicate Arch the star.|nps:arch
wy-yellowstone|Yellowstone National Park|Yellowstone|Yellowstone National Park|Old Faithful, hot springs in every color, bison and bears. Most roads close to cars in winter.|nps:yell
wy-grand-teton|Grand Teton National Park|Grand Teton|Moose|Sharp, snowy peaks rising straight up from the lakes and the valley.|nps:grte
wy-devils-tower|Devils Tower|Devils Tower|Devils Tower|An 867-foot rock tower with a paved trail around it. You may know it from Close Encounters.|nps:deto
ca-yosemite|Yosemite National Park|Yosemite|Yosemite Valley|Huge granite cliffs and some of the tallest waterfalls in the country, fullest in May and June.|nps:yose
ca-golden-gate|Golden Gate Bridge|Golden Gate Bridge|San Francisco|Walk or bike across the famous orange bridge, or see it from the overlooks on each side.|
ca-big-sur|Bixby Creek Bridge|Big Sur: Bixby Bridge|Monterey|The bridge on Highway 1 where the mountains meet the ocean. Check for road closings first.|-
or-crater-lake|Crater Lake National Park|Crater Lake|Crater Lake|The deepest lake in the country, very blue, in an old volcano. Snow closes the rim road much of the year.|nps:crla
or-cannon-beach|Haystack Rock|Cannon Beach: Haystack Rock|Cannon Beach|A 235-foot rock on a wide beach, with tide pools at low tide and puffins in spring and summer.|-
or-multnomah|Multnomah Falls|Multnomah Falls|Corbett|A 620-foot double waterfall with a footbridge across the middle, half an hour from Portland.|
wa-rainier|Mount Rainier National Park|Mount Rainier|Ashford|A giant snow-covered volcano with wildflower meadows in late July and August.|nps:mora
wa-olympic|Olympic National Park|Olympic National Park|Port Angeles|Mossy rain forest, wild beaches and mountain views, all in one park.|nps:olym
wa-pike-place|Pike Place Market|Pike Place Market|Seattle|Flying fish, flowers, food stalls and shops, going since 1907.|
ak-denali|Denali National Park and Preserve|Denali National Park|Denali Park|The tallest mountain in North America, with bears, moose and caribou along one long park road.|nps:dena
ak-kenai-fjords|Kenai Fjords National Park|Kenai Fjords|Seward|Glaciers that break off into the sea, with whales and puffins on the boat tours.|nps:kefj
ak-mendenhall|Mendenhall Glacier|Mendenhall Glacier|Juneau|A blue river of ice you can see from an easy trail, just outside Juneau.|-
hi-volcanoes|Hawaiʻi Volcanoes National Park|Hawaiʻi Volcanoes National Park|Volcano|Steam vents, lava tubes and one of the most active volcanoes on Earth.|nps:havo
hi-hana|Hana Highway|Road to Hana|Hana|About 64 miles, hundreds of curves, and waterfalls along the way. Give it the whole day.|-
hi-pearl-harbor|USS Arizona Memorial|Pearl Harbor: USS Arizona Memorial|Honolulu|The memorial over the sunken battleship. Reserve a time before you go.|nps:perl
"""
P50 = []
for _l in _T.strip().splitlines():
    _i, _pg, _n, _t, _w, _u = _l.split("|")
    P50.append((_i, _i[:2].upper(), _pg, 0, _n, _t, _w, False if _u == "-" else None if not _u else f"https://www.nps.gov/{_u[4:]}/index.htm" if _u.startswith("nps:") else _u, None))
# What kind of place each one is (the app's "What kind?" list). Every id in places_text.py and here is in exactly one line.
KIND = {
    "park": "la-lake-martin fl-myakka ar-petit-jean ar-devils-den ar-whitaker-point ar-mount-magazine ar-buffalo-river ar-pinnacle ar-lake-ouachita ar-crater-diamonds tn-kuwohi tn-reelfoot mo-elephant-rocks ok-wichita-mountains ok-beavers-bend ok-gloss-mountain tx-enchanted-rock tx-big-bend tx-palo-duro tx-caddo-lake tx-dinosaur-valley la-chicot ms-tishomingo al-little-river fl-everglades wv-new-river il-starved-rock ks-tallgrass mi-pictured-rocks mn-voyageurs nd-roosevelt oh-hocking-hills sd-badlands sd-custer me-acadia vt-quechee ny-lake-placid az-grand-canyon az-antelope az-sedona nm-white-sands co-rocky-mountain co-garden-gods id-craters id-coeur-dalene mt-glacier mt-flathead nv-valley-of-fire ut-zion ut-bryce ut-arches wy-yellowstone wy-grand-teton wy-devils-tower ca-yosemite or-crater-lake wa-rainier wa-olympic ak-denali ak-kenai-fjords ak-mendenhall hi-volcanoes",
    "water": "fl-silver-springs fl-rainbow-springs fl-blue-spring fl-wakulla fl-ichetucknee fl-falling-waters ar-mammoth-spring tn-fall-creek-falls tn-burgess-falls tn-cummins-falls mo-shut-ins mo-big-spring ok-turner-falls ok-natural-falls ok-chickasaw tx-hamilton-pool wv-blackwater nh-flume ny-niagara id-shoshone or-multnomah",
    "beach": "fl-st-andrews fl-bahia-honda fl-caspersen ms-ship-island al-gulf-shores nc-hatteras sc-myrtle-beach in-dunes mi-sleeping-bear ma-cape-cod ri-block-island nj-atlantic-city de-rehoboth de-henlopen md-assateague md-ocean-city nv-tahoe or-cannon-beach",
    "cave": "fl-millhopper tn-ruby-falls tn-lost-sea mo-meramec mo-fantastic-caverns tx-natural-bridge ky-mammoth-cave va-luray nm-carlsbad",
    "hist": "fl-castillo fl-dry-tortugas ar-hot-springs ar-central-high ar-cash-home tn-civil-rights tn-graceland tn-ryman tn-parthenon mo-twain mo-ha-ha-tonka ok-okc-memorial tx-alamo tx-lexington la-whitney la-poverty-point la-old-capitol la-cane-river ms-vicksburg ms-windsor-ruins ms-elvis-birthplace ms-biloxi-light ms-rowan-oak ms-emerald-mound nc-biltmore va-williamsburg wv-harpers-ferry in-west-baden ne-chimney-rock ct-gillette ct-mystic me-portland-head mn-split-rock wi-cana-island ma-freedom-trail ri-breakers pa-gettysburg pa-fallingwater de-nemours co-mesa-verde mt-little-bighorn sd-rushmore hi-pearl-harbor",
    "museum": "fl-ravine-gardens fl-bok-tower fl-kennedy fl-vizcaya ar-garvan ar-crystal-bridges mo-botanical mo-city-museum mo-wwi ok-philbrook ok-cowboy tx-space-center tx-mcdonald la-jungle-gardens la-wwii ms-delta-blues ms-bb-king al-rocket-center sc-brookgreen ia-river-museum ks-cosmosphere oh-rock-hall wi-harley ct-yale nj-grounds",
    "road": "fl-coral-castle ar-old-mill ar-war-eagle ok-blue-whale ok-golden-driller tx-cadillac-ranch ms-petrified-forest il-chain-of-rocks ia-field-of-dreams ks-monument-rocks ne-carhenge nd-enchanted-highway wi-house-on-rock nj-lucy az-thing vt-ben-jerry",
    "drive": "tn-cades-cove ok-talimena ms-natchez-trace nc-blue-ridge va-shenandoah ky-bourbon-trail nh-kancamagus ca-big-sur hi-hana",
    "fun": "fl-weeki-wachee ar-turpentine tn-dollywood mo-silver-dollar ga-aquarium ky-churchill-downs in-speedway mn-mall ne-zoo oh-cedar-point nh-mount-washington pa-hershey il-chicago-river wi-dells",
    "town": "mo-gateway-arch tx-river-walk la-jackson-square fl-key-west ga-savannah ga-helen sc-rainbow-row ia-amana mi-mackinac nd-medora me-bar-harbor ma-salem ri-cliff-walk vt-stowe ny-times-square nj-cape-may md-inner-harbor nm-santa-fe nv-strip ca-golden-gate wa-pike-place",
}
KINDOF = {i: k for k, s in KIND.items() for i in s.split()}
assert sum(len(s.split()) for s in KIND.values()) == len(KINDOF), "an id is in two kinds"
