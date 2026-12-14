"""
SAVE AS: places_food_text.py   LOCATION: C:/MarvelApps/triphub/tools/places_food_text.py
The words for Scott's restaurant list (TripHub_Restaurant_Catalog.json, 12/13) in our own words, five to a state in the list's order
(Arkansas has 25, then the extra ones from his Arkansas list). One line each:  kind|name to show|what it's known for
kind: bbq burger diner steak sea pizza mex sweet eat. Address, website and open / closed are checked in food_check.json, never typed here.
A line starting with "-" is left out on purpose (closed or can't be confirmed), with the reason.
"""
T = """
AL
bbq|Dreamland Bar-B-Que|Ribs over a hickory fire since 1958, with white bread and sauce.
eat|The Bright Star|Open since 1907 and a James Beard America's Classic, known for its Greek-style fish and steaks.
bbq|Big Bob Gibson Bar-B-Q|The home of Alabama white sauce, and of smoked chicken, since 1925.
sea|Wintzell's Oyster House|Oysters since 1938, under walls covered with funny old sayings.
sea|The Gulf|Fish sandwiches and burgers served from shipping containers right on the beach.
AK
sea|The Chart Room|Seafood at the very end of the Homer Spit, with water and mountains out the window.
sea|The Saltry|You come by boat: a summer seafood place on the boardwalk in Halibut Cove.
diner|Snow City Cafe|A busy Anchorage breakfast spot. Look for the eggs Benedict with crab cakes.
eat|The Pump House|Dinner on the Chena River, in a building from the gold-mining days.
sea|Tracy's King Crab Shack|King crab legs on the Juneau waterfront. Open in cruise season, spring to fall.
AZ
mex|El Charro Café|Family-run since 1922, with beef dried in the sun on the roof.
eat|The Hudson|Dinner with a wide view of the red rocks.
pizza|Pizzeria Bianco|Wood-fired pizza from a James Beard winning chef.
burger|Diablo Burger|Burgers from local open-range beef, served on an English muffin.
eat|The Turquoise Room|Southwest cooking inside La Posada, a grand old railroad hotel.
AR
burger|The Ohio Club|A downtown bar going back to 1905, with burgers and live music.
=ar-eat-mcclards
diner|The Pancake Shop|Pancakes and breakfast on Central Avenue since 1940.
=ar-eat-stobys
steak|Doe's Eat Place|Big steaks for sharing and hot tamales in a plain old downtown building.
burger|Cotham's in the City|Home of the Hubcap Burger, big enough to share.
=ar-eat-jones
eat|Rhoda's Famous Hot Tamales|Hot tamales and homemade pies from a little Delta kitchen.
sea|Catfish Hole|Fried catfish and hushpuppies, a Razorback game-day favorite.
steak|Herman's Ribhouse|Ribs and steaks in a little old roadhouse, a Fayetteville favorite since the 1960s.
=ar-eat-wrights
eat|The Preacher's Son|Dinner in a 1904 church with bright stained glass.
eat|The Hive|Southern cooking inside the 21c hotel, just off the square.
eat|Local Flavor Cafe|A cozy downtown favorite for lunch and dinner.
=ar-eat-ed-walkers
bbq|Neumeier's Rib Room|Ribs and smoked meat in downtown Fort Smith.
diner|The Old South|A neon diner from 1947, still serving plate lunches.
steak|501 Steakhouse|A Jonesboro steakhouse for a nice night out.
bbq|Dixie Pig|Chopped pork sandwiches from the same family since 1923.
burger|Tacker's Shake Shack|Burgers, plate lunches and shakes at a family place near Interstate 55.
steak|Taylor's Steakhouse|Aged steaks in a plain little building in the Delta.
sea|JoJo's Catfish Wharf|Catfish with a view over the White River.
sea|Fred's Fish House|Catfish with all the trimmings, near Lake Norfork.
steak|Cattleman's Steak House|An old-style steakhouse on State Line Avenue.
pizza|MuleKick|Pizza, coffee and music in Magnolia.
CA
sea|Tadich Grill|California's oldest restaurant, going back to 1849. Try the cioppino.
eat|Philippe the Original|French dip sandwiches since 1908, with sawdust on the floor.
burger|Hodad's|Huge burgers near the sand in Ocean Beach, under a wall of license plates.
eat|Duarte's Tavern|Artichoke soup and olallieberry pie, in the same family since 1894.
diner|Madonna Inn Copper Cafe|Comfort food and giant slices of cake at a famously pink roadside inn.
CO
steak|The Fort|Buffalo steaks in an adobe copy of an old trading fort, with Denver's lights below.
mex|El Taco de Mexico|A James Beard America's Classic. Get the green chile burrito.
eat|The Rabbit Hole|Dinner underground, with an Alice in Wonderland look.
steak|The Buckhorn Exchange|Denver's oldest restaurant, from 1893, with game meat and walls of mounted animals.
steak|The Ore House|Hand-cut steaks in downtown Durango since 1972.
CT
pizza|Frank Pepe Pizzeria Napoletana|Coal-fired pizza since 1925. The white clam pie is the famous one.
pizza|Colony Grill|Thin bar pizza with hot oil, since 1935.
sea|Abbott's Lobster in the Rough|Hot lobster rolls at picnic tables on the water. Open in the warm months.
burger|Louis' Lunch|Burgers on toast since 1895, cooked in upright iron broilers. No ketchup.
eat|The White Horse|A country pub near Lake Waramaug.
DE
eat|Mrs. Robino's|Homemade pasta in Wilmington's Little Italy since 1940.
eat|Dogfish Head Brewings & Eats|Where Dogfish Head beer began, a short walk from the beach.
sea|The Wheelhouse|Seafood on the canal in Lewes.
eat|The House of William & Merry|A husband-and-wife team cooks dinner in a converted house.
sea|Big Fish Grill|Fresh fish at a busy family place on the beach highway.
FL
sea|Joe's Stone Crab|Stone crab claws since 1913, in season from mid-October to May 1.
eat|Columbia Restaurant|Florida's oldest restaurant, from 1905, in Ybor City. Get the 1905 Salad.
sea|The Old Salty Dog|Battered hot dogs and fried fish by the water.
diner|Blue Heaven|Breakfast in the yard with roosters walking by, and tall key lime pie.
sea|The Back Porch|Grilled fish sandwiches right on the beach.
GA
eat|The Olde Pink House|Southern supper in a pink mansion from 1771.
burger|The Varsity|Chili dogs, onion rings and frosted orange shakes at a giant drive-in from 1928.
eat|Mrs. Wilkes Dining Room|Strangers share a table and pass the fried chicken. Weekday lunch; come early.
eat|The Dillard House|All-you-can-eat family-style country cooking in the mountains.
bbq|Fresh Air Barbecue|Chopped pork and Brunswick stew since 1929.
HI
sea|Mama's Fish House|Fresh fish on the beach, with the fisherman's name on the menu. Book far ahead.
eat|Helena's Hawaiian Food|Kalua pig, dried short ribs and poi since 1946. A James Beard America's Classic.
sea|Huggo's|Dinner right over the water in Kona.
diner|Kountry Kitchen|Big breakfasts on Kauai's east side.
sea|Fish Hopper|Seafood with a view of Kailua Bay.
ID
eat|The Snake Pit|An old log tavern by the river, from the silver-mining days.
burger|Westside Drive In|Finger steaks, and ice cream made to look like a baked potato.
steak|The Pioneer Saloon|Prime rib and giant baked potatoes, under old western gear.
steak|The Sandpiper|Steaks and seafood near the Snake River.
eat|Snake River Grill|Local fish, steaks and burgers in the Hagerman Valley.
IL
pizza|Lou Malnati's|Chicago deep dish with a butter crust.
eat|Mr. Beef|Italian beef sandwiches, at the shop that inspired the TV show The Bear.
eat|Cozy Dog Drive In|Corn dogs on old Route 66, from the family that has sold them since the 1940s.
bbq|17th Street Barbecue|Ribs from a family of barbecue world champions.
eat|White Fence Farm|Fried chicken and corn fritters at a giant old farmhouse on Route 66.
IN
steak|St. Elmo Steak House|Steaks since 1902, and a shrimp cocktail that clears your head.
burger|Triple XXX Family Restaurant|A striped root beer stand from 1929, with fresh chop steak burgers.
burger|Hinkle's Hamburgers|Little griddled burgers and shakes at an old downtown counter.
eat|The Log Inn|Family fried chicken dinners in a stagecoach stop from 1825.
eat|Schnitzelbank|German plates, with a singing glockenspiel clock out front.
IA
bbq|Jethro's BBQ|Smoked meat and wings, an Iowa-grown barbecue name.
diner|The Machine Shed|Farm-size breakfasts and giant cinnamon rolls.
diner|Hamburg Inn No. 2|Famous for pie shakes, and a stop for candidates for president.
eat|Breitbach's Country Dining|Iowa's oldest restaurant, since 1852, above the Mississippi. Save room for pie.
burger|Canteen Lunch in the Alley|Loose-meat sandwiches at a tiny counter tucked under a parking ramp.
KS
eat|Hays House 1857|Feeding travelers on the Santa Fe Trail since 1857.
bbq|Joe's Kansas City Bar-B-Que|Famous barbecue inside a working gas station.
burger|The Cozy Inn|Tiny onion burgers since 1922. You'll smell like them all day.
eat|Carriage Crossing|Home cooking and tall pies in Amish country.
burger|The Anchor|Burgers and a long beer list in Wichita.
KY
eat|J. Graham's Cafe at the Brown Hotel|The Hot Brown sandwich was born at this hotel in the 1920s.
eat|Jack Fry's|Dinner and jazz in a 1933 room full of old horse racing and boxing photos.
bbq|Moonlite Bar-B-Q Inn|Barbecued mutton, Owensboro's own, on a big buffet.
eat|Hall's on the River|Beer cheese and fried banana peppers on the Kentucky River.
eat|The Beaumont Inn|Aged country ham and fried chicken in a former girls' college from 1845.
LA
sweet|Café du Monde|Beignets and chicory coffee by Jackson Square, since 1862.
eat|Commander's Palace|Grand Creole dining in the Garden District since 1893.
eat|Prejean's|Gumbo, crawfish and a giant stuffed alligator named Big Al.
sea|Herby-K's|Home of the Shrimp Buster, since 1936.
sea|Middendorf's|Paper-thin fried catfish by the water since 1934.
ME
sea|Red's Eats|Lobster rolls piled high at a little stand by the bridge. Open spring to fall.
sea|The Clam Shack|Lobster rolls by the bridge into Kennebunkport. Open spring to fall.
diner|Becky's Diner|Breakfast on the working waterfront, open early for the fishermen.
eat|Jordan Pond House|Popovers on the lawn inside Acadia National Park. Open spring to fall.
eat|The Lost Kitchen|Dinner in an old mill. Seats go by a postcard drawing each spring.
MD
sea|Phillips Seafood|Crab cakes at Baltimore's Inner Harbor.
eat|Thrasher's French Fries|Boardwalk fries with vinegar since 1929. No ketchup.
sea|Cantler's Riverside Inn|Pick steamed crabs at long tables on the creek.
sea|The Crab Claw|Steamed crabs over the harbor in St. Michaels. Open spring to fall.
eat|Schmankerl Stube|Bavarian cooking in downtown Hagerstown since 1988.
MA
sea|Union Oyster House|America's oldest restaurant, from 1826, on the Freedom Trail.
diner|Miss Worcester Diner|A 1948 diner car in the city that built so many of them.
sea|Woodman's of Essex|They say the fried clam was born here in 1916.
eat|The Red Lion Inn|New England dinners in a big white inn from the 1770s, with a porch full of rockers.
sea|Arnold's Lobster & Clam Bar|Fried clams, lobster rolls and mini golf on Cape Cod. Open in the warm months.
MI
eat|Lafayette Coney Island|Detroit coney dogs, right next door to its old rival.
burger|Clyde's Drive-In|Big burgers brought to your car in the Upper Peninsula. Open spring to fall.
eat|Zingerman's Delicatessen|Corned beef sandwiches from a deli known across the country.
eat|The Cherry Hut|Tart cherry pie since 1922. Open in summer and fall.
eat|Legs Inn|Polish food in a wild driftwood and stone lodge above Lake Michigan. Open in summer and fall.
MN
burger|Matt's Bar|Home of the Jucy Lucy, a burger with the cheese melted inside.
burger|Gordy's Hi-Hat|A 1960 drive-in for burgers and onion rings. Open spring to fall.
sweet|Betty's Pies|Pie and lunch on the Lake Superior shore since 1956.
eat|New Scenic Café|Careful cooking with a Lake Superior view, north of Duluth.
eat|The Olde Triangle Pub|An Irish pub near the Mississippi and the eagle center.
MS
steak|Doe's Eat Place|Giant steaks and hot tamales in an old grocery since 1941. A James Beard America's Classic.
bbq|The Shed BBQ|Ribs and live blues in a roadside shed that looks built from junk.
sea|The Mayflower Cafe|Fresh Gulf fish and comeback sauce under the neon since 1935.
sea|Mary Mahoney's Old French House|Gulf seafood in a house from 1737.
eat|The Dinner Bell|Southern dishes spin past on a big round table. Take what you like.
MO
bbq|Arthur Bryant's Barbeque|Kansas City barbecue that presidents come for. Get the burnt ends.
eat|Lambert's Cafe|Home of throwed rolls: you catch your bread from across the room.
bbq|Pappy's Smokehouse|Dry-rub St. Louis ribs. When they run out, they close.
diner|College Street Cafe|Breakfast and plate lunches on old Route 66.
sweet|The Blue Owl|Home of the Levee High apple pie, a mountain of apples.
MT
steak|The Depot|Steaks by the old railroad tracks in downtown Missoula.
eat|Montana Club|Burgers, steaks and breakfast at a hometown favorite.
burger|The Burger Dive|Burgers that have won national contests.
burger|Haufbrau House|Burgers, beer and open-mic music in a much-loved college bar.
diner|Buffalo Cafe|Big breakfasts downtown, on the way to Glacier.
NE
steak|Gorat's|Warren Buffett's favorite steakhouse, open since 1944.
eat|Runza|The beef and cabbage bun Nebraska grew up on, since 1949.
steak|Ole's Big Game Steakhouse|Steaks among more than 200 mounted animals, since 1933.
steak|The Peppermill|Sandhills beef in the middle of cattle country.
eat|The Lodge|A Kearney stop close to Interstate 80.
NV
eat|Peppermill Restaurant|Neon, mirrors and a fireside lounge on the Strip since 1972.
burger|Middlegate Station|A lonely bar and burger stop on Highway 50, the Loneliest Road in America.
eat|Louis' Basque Corner|Family-style Basque dinners at shared tables since 1967.
eat|The Star Hotel|A Basque boarding house from 1910, with steaks and big shared sides.
eat|J.T. Basque Bar & Dining Room|Big family-style Basque meals, not far from Lake Tahoe.
NH
diner|Red Arrow Diner|A tiny diner from 1922 where candidates come to shake hands.
eat|Pickity Place|A set garden lunch at the cottage drawn in a Little Red Riding Hood book. Book ahead.
eat|The Common Man|The first Common Man, a cozy New England place since 1971.
diner|Polly's Pancake Parlor|Pancakes, maple syrup and mountain views since 1938.
sea|The Beach Plum|Lobster rolls and ice cream across from the beach. Open in the warm months.
NJ
diner|Tops Diner|A big, polished diner with a menu to match, since 1942.
sweet|Holsten's|The ice cream parlor from the last scene of The Sopranos.
eat|White House Subs|Overstuffed subs since 1946.
sea|The Lobster House|Seafood on the docks beside the fishing boats.
pizza|Santillo's Brick Oven Pizza|Old brick-oven pizza from a family bakery. Takeout only.
NM
mex|El Pinto|Red and green chile on big garden patios.
mex|The Shed|Red chile enchiladas in an adobe from 1692, just off the Plaza.
mex|La Posta de Mesilla|Dinner in an 1840s adobe that was a stagecoach stop.
mex|Mary & Tito's Cafe|Red chile so good it won a James Beard award.
mex|The Range Cafe|New Mexico comfort food on the old main street.
NY
eat|Katz's Delicatessen|Pastrami on rye since 1888. Don't lose your ticket.
eat|Anchor Bar|The bar that says it made the first Buffalo wings, in 1964.
bbq|Dinosaur Bar-B-Que|A bikers' barbecue joint that grew up, downtown since 1988.
eat|American Bounty|Students at the country's famous cooking school make your dinner.
eat|Lake Placid Pub & Brewery|House-made beer and burgers above Mirror Lake.
NC
bbq|Lexington Barbecue|Pork shoulder cooked over wood coals, with red slaw.
bbq|Skylight Inn BBQ|Whole hog over wood coals, chopped with crisp skin, since 1947.
diner|Biscuit Head|Giant biscuits with a choice of gravies and a jam bar.
sea|Calabash Seafood Hut|Fried shrimp and flounder in the town that named the style.
steak|The Angus Barn|Steaks in a big red barn since 1960.
ND
diner|Kroll's Diner|German-Russian comfort food, like dumpling soup and beef in fried dough.
-|Little Cottage Cafe|closed for good October 1, 2025
steak|Pitchfork Steak Fondue|Steaks cooked on pitchforks, outdoors above the Badlands. Summer only.
eat|The Toasted Frog|Wood-fired pizza and dinner plates downtown.
eat|Würst Bier Hall|Sausages and long shared tables in downtown Fargo.
OH
eat|Skyline Chili|Cincinnati chili over spaghetti, under a pile of cheese.
steak|The Pine Club|Steaks and stewed tomatoes in a knotty-pine room since 1947. No reservations.
eat|Schmidt's Sausage Haus|Bratwurst, and cream puffs the size of your fist, in German Village.
eat|Slyman's|Corned beef stacked so high you'll take half home.
eat|Tony Packo's|Hungarian hot dogs since 1932, made famous by the TV show M*A*S*H.
OK
steak|Cattlemen's Steakhouse|Steaks in Stockyards City since 1910.
burger|Sid's Diner|Fried-onion burgers, the El Reno way.
diner|Clanton's Cafe|Chicken-fried steak on Route 66 since 1927.
eat|Ike's Chili|Bowls of chili since 1908.
burger|Meers Store & Restaurant|Longhorn burgers as wide as a plate, by the Wichita Mountains.
OR
eat|Huber's Cafe|Portland's oldest restaurant, from 1879. Turkey dinners and flaming Spanish coffee.
sea|Mo's|Clam chowder on the Newport bayfront since the 1940s.
steak|Cowboy Dinner Tree|A huge steak or a whole chicken, that's the menu. Book ahead and bring cash.
diner|The Original Pancake House|The very first one, since 1953. Get the Dutch Baby.
sea|Bandon Fish Market|Fish and chips on the harbor.
PA
eat|Pat's King of Steaks|Cheesesteaks since 1930, from the stand that says it invented them.
eat|Dobbin House Tavern|Candlelit dinners in a Gettysburg house from 1776.
eat|Primanti Bros.|Sandwiches with the fries and slaw inside, since 1933.
eat|Shady Maple Smorgasbord|A giant Pennsylvania Dutch buffet.
eat|The Tap Room at Hotel Bethlehem|Lunch and dinner in a grand 1922 hotel downtown.
RI
eat|White Horse Tavern|One of America's oldest taverns, from 1673.
sea|Aunt Carrie's|Clam cakes and chowder by Point Judith since 1920. Open in the warm months.
sea|Iggy's Doughboys & Chowder House|Fried dough, clam cakes and chowder by the water.
eat|Olneyville New York System|Hot wieners all the way. A James Beard America's Classic.
sea|Matunuck Oyster Bar|Oysters raised in the pond right beside it.
SC
eat|Husk|Southern cooking with Southern ingredients, in an 1890s house.
sea|Bowens Island Restaurant|Steamed oysters by the shovelful, out on the marsh.
bbq|Scott's Bar-B-Que|Whole hog over wood coals since 1972.
burger|The Beacon Drive-In|Order fast! Your burger comes under a hill of onion rings and fries.
sea|Sea Captain's House|Low Country seafood in a 1930 beach cottage on the ocean.
SD
eat|Wall Drug Cafe|Free ice water, five-cent coffee and hot beef sandwiches by the Badlands.
burger|Nick's Hamburger Shop|Little burgers at the counter since 1929.
diner|Tally's Silver Spoon|Diner breakfasts, dressed up a little, in downtown Rapid City.
steak|The Alpine Inn|Dinner is filet mignon, in two sizes, in an old hotel. Come early.
eat|The Pheasant|A longtime Brookings family restaurant.
TN
eat|Loveless Cafe|Biscuits, country ham and fried chicken under the old neon sign.
bbq|Charlie Vergos' Rendezvous|Dry-rub ribs in a basement down a Memphis alley since 1948.
eat|The Old Mill Restaurant|Southern plates beside a mill from 1830 that still grinds.
eat|Hattie B's Hot Chicken|Nashville hot chicken, from no heat at all to way too much.
eat|Public House|Southern comfort food at Warehouse Row.
TX
steak|The Big Texan|Eat a 72-ounce steak dinner in an hour and it's free.
bbq|Franklin Barbecue|The brisket people line up for in the morning.
mex|Mi Tierra Cafe y Panaderia|In Market Square since 1941, with a bakery case full of Mexican sweet bread.
bbq|The Salt Lick BBQ|Barbecue around a big open pit in the Hill Country.
sea|Gaido's|Gulf seafood on the Seawall since 1911.
UT
mex|Red Iguana|Famous for its moles, in more colors than you knew there were.
steak|Maddox Ranch House|Steaks, fried chicken and rolls with raspberry butter since 1949.
eat|Hell's Backbone Grill|Farm cooking in tiny Boulder, between the canyons. Open spring to fall.
eat|The Spotted Dog|Dinner with Zion's cliffs overhead.
diner|Moab Diner|Breakfast all day and green chile, before the parks.
VT
diner|Blue Benn Diner|A 1940s diner car with a very long menu.
eat|The Dorset Inn|Dinner by the village green, at an inn from 1796.
eat|Hen of the Wood|Vermont cheese, mushrooms and a wood fire.
diner|The Wayside Restaurant|Yankee home cooking since 1918.
eat|The Warren Store|Sandwiches on the deck over the brook.
VA
eat|The Inn at Little Washington|One of the country's most famous fancy dinners, in a tiny mountain village.
burger|Texas Inn|The Cheesy Western, at the counter since 1935.
eat|The Apple House|Apple butter donuts on the way to Skyline Drive.
eat|The Virginia Diner|Peanuts, country ham and peanut pie since 1929.
eat|Blue Talon Bistro|French comfort food next to the historic area.
WA
sea|Pike Place Chowder|Bowls of chowder that keep winning contests.
sea|The Crab Pot|They pour the seafood right on the table. Grab your mallet.
eat|The Herbfarm|A long fixed dinner with a new theme through the year. Book ahead.
eat|Andreas Keller|Bratwurst and roast chicken down in the cellar.
eat|Steam Plant Restaurant|Eat inside an old steam plant, with its pipes still in place.
WV
sea|Coleman's Fish Market|A fried fish sandwich on white bread, in the old Centre Market since 1914.
eat|Hillbilly Hot Dogs|Hot dogs with everything, eaten in an old school bus.
eat|The Secret Sandwich Society|Good sandwiches near the New River Gorge.
eat|The Purple Fiddle|Live mountain music, sandwiches and ice cream near Blackwater Falls.
eat|The Bavarian Inn|German dinners above the Potomac River.
WI
burger|Solly's Grille|Butter burgers, and they mean butter. Since 1936.
burger|Kopp's Frozen Custard|Jumbo burgers, and new custard flavors every day.
eat|Al Johnson's Swedish Restaurant|Swedish pancakes, with goats on the grass roof in summer.
eat|The Old Fashioned|Cheese curds and Wisconsin beer across from the Capitol.
steak|Ishnala Supper Club|A log supper club above Mirror Lake. Open spring to fall.
WY
steak|The Irma|Buffalo Bill's own hotel from 1902, with his cherrywood bar.
diner|The Bunnery|Breakfast and fresh bread just off the Jackson square.
eat|The Albany|Comfort food across from the old train depot.
eat|Occidental Saloon|An Old West saloon in a hotel going back to 1880.
burger|Gannett Grill|Burgers and pizza in Lander, by the Wind River Mountains.
"""
# The rest of his Arkansas list (the second paste, 12/13). key = the line in food_check.json
X = """
x00|eat|The Root Cafe|Little Rock|Local farm food, burgers and breakfast on South Main.
x01|eat|The Pantry|Little Rock|Czech and German cooking in west Little Rock.
x02|diner|@ the Corner|Little Rock|A modern downtown diner, best known for breakfast.
x03|eat|El Sur Street Food Co.|Little Rock|Honduran street food on South Main.
x06|mex|Local Lime|Little Rock|Tacos, guacamole and margaritas in west Little Rock.
x07|eat|Taj Mahal Indian Kitchen|Conway|Curries and tandoori plates in Conway.
x08|eat|VAULT|Hot Springs|A dressed-up dinner right on Central Avenue.
x09|eat|Steinhaus Keller|Hot Springs|German food and beer in a cellar downtown.
x10|eat|The GOAT|Hot Springs|Greek and Mediterranean grill plates, and burgers too.
x11|diner|Home Plate Cafe|Hot Springs Village|Breakfast, plate lunches and fresh baking.
x12|eat|Atlas The Restaurant|Fayetteville|A dressed-up dinner just off the square.
x13|eat|Sushi House|Bentonville|Sushi rolls and Japanese plates.
x14|eat|Ermilio's|Eureka Springs|You pick the pasta and the sauce, in an old house on the hill. Go early, there's often a wait.
x15|eat|Mont Thai Cuisine|Mountain Home|A small, friendly Thai place.
x16|eat|Cooyon's|Mountain Home|Cajun food, up in the Ozarks.
x17|eat|Momos & Grill|Mountain Home|Nepalese dumplings and curry, a nice surprise in Mountain Home.
x18|eat|Native Brew Works|Jonesboro|A local brewery with food and a laid-back room.
x19|eat|Pella Cafe|Jonesboro|Greek and Mediterranean food in Jonesboro.
x20|eat|Mother Kelley's|Texarkana|Southern home cooking in a cozy place on State Line Avenue.
x21|eat|Hella Fresh Kitchen|El Dorado|Burgers, sandwiches and fresh salads downtown.
"""
