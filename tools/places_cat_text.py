"""
SAVE AS: places_cat_text.py   LOCATION: C:/MarvelApps/triphub/tools/places_cat_text.py
Our own words for Scott's 1,250 attractions (his catalog, 12/13). Per state: start of the name | kind | words.   kinds: park water beach cave hist museum
fun odd road town drive (dontmiss.js DM_KINDS).   A kind of "-" = left out, and why. places_cat_make.py puts it together and refuses a name it can't match.
"""
W = {}
W["AL"] = """
Cheaha State|park|The highest spot in Alabama, with a stone lookout tower and a lodge on the mountaintop.
Cathedral Caverns|cave|A cave with a huge mouth and one of the biggest stalagmites you'll see anywhere.
Dismals Canyon|park|A mossy green canyon where tiny glowworms light up the walls on warm nights. Closed in winter.
DeSoto Falls|water|A tall waterfall you can look down on from a short walk near Mentone.
Noccalula|water|A 90-foot waterfall with a path that goes behind it.
High Falls|water|A wide waterfall with a natural bridge beside it, near Lake Guntersville.
Little River Falls|water|The start of Little River Canyon. It roars after a good rain.
Moss Rock|park|Big mossy boulders, little falls and easy trails just outside Birmingham.
Lookout Mountain|road|A long drive along the mountaintop, from Gadsden up into Georgia and Tennessee.
Cheaha Bald|park|An easy boardwalk to rocks that look out over miles of forest.
Dauphin Island|beach|Quiet Gulf beaches, an old fort and lots of birds, at the end of a long bridge.
Monte Sano|park|Mountaintop views and wooded trails right above Huntsville.
Weeks Bay|park|Boardwalks over a marsh and a bog where pitcher plants grow.
Birmingham Civil|museum|The story of the civil rights movement, across from the 16th Street Baptist Church.
Edmund Pettus|hist|The bridge where the Selma marchers were beaten in 1965. You can walk across it.
Fort Morgan|hist|A star-shaped brick fort that guarded Mobile Bay in the Civil War.
Tuskegee Airmen|hist|The airfield where America's first Black military pilots learned to fly.
USS Alabama|museum|Climb through a World War II battleship and a submarine.
Barber|museum|The biggest motorcycle collection in the world, five floors of it.
Bellingrath|park|Gardens with flowers all year, and millions of lights at Christmas.
Unclaimed Baggage|odd|The store that sells what's inside lost airline luggage.
Ave Maria|odd|Little stone and concrete copies of famous buildings, all made by one monk.
"""
W["LA"] = """
Avery Island|-|already on the map
Poverty Point|-|already on the map
Jean Lafitte|park|Swamp boardwalks, a battlefield and Cajun culture centers, in six places around south Louisiana.
Kisatchie|park|Pine hills, sandstone rocks and quiet trails, in Louisiana's only national forest.
Fontainebleau|park|Old oaks, sugar mill ruins and a beach on Lake Pontchartrain.
Grand Isle State|beach|A Gulf beach and fishing pier at the very end of the road.
Sicily Island|water|A small waterfall hidden in the hills, which is rare in Louisiana.
Lake Claiborne|water|A clear lake with a swimming beach and campsites, in the north Louisiana pines.
Atchafalaya|park|The country's biggest river swamp: cypress, birds and alligators.
Lake Pontchartrain|water|Sit under the oaks and watch the sun set over the huge lake.
Cameron|park|A boardwalk through the marsh where alligators and wading birds live.
Bayou Teche|road|Follow the slow bayou past plantation homes, live oaks and Cajun towns.
Longue Vue|park|A grand house with fountain gardens, in New Orleans.
Lake Fausse|park|Cabins, canoe trails and cypress swamp at the edge of the Atchafalaya.
Fort St. Jean|hist|A log fort rebuilt the way the French made it in the early 1700s.
Chalmette|hist|The field where Andrew Jackson won the Battle of New Orleans in 1815.
Tabasco|fun|See how the famous hot sauce is made, right where it started.
Mardi Gras World|fun|Walk through the workshop where the parade floats are built.
Audubon Aquarium|fun|Sharks, penguins and a Gulf tank on the New Orleans riverfront.
Sci-Port|museum|Hands-on science and a big dome theater for kids, on the Shreveport riverfront.
"""
W["MS"] = """
Gulf Islands|beach|White-sand islands and a quiet bayou with trails, along the Gulf.
Natchez State|park|A lake known for big bass, with cabins and campsites in the woods.
Clark Creek Natural|water|Steep trails to dozens of small waterfalls in the southwest corner of the state.
De Soto|park|Miles of pine forest with canoe creeks and long trails.
Dunn|water|A 65-foot waterfall beside an old grist mill.
Clark Creek waterfalls|-|the same place as Clark Creek Natural Area
Ross Barnett|water|A big lake by Jackson for boats, fishing and sunsets.
Biloxi Beach|beach|Miles of white sand right along Highway 90.
Great River|-|a road thousands of miles long through ten states, not one stop
Buccaneer|beach|Campsites under the oaks and a water park, next to the beach.
Gulf Coast Scenic|road|Beaches and old oaks beside the water, from Bay St. Louis to Ocean Springs.
Grand Gulf|hist|Civil War forts, old buildings and an overlook on the Mississippi River.
Natchez National|hist|A grand mansion, a fort site and the home of a free Black barber who kept a diary.
Medgar|hist|The home of civil rights leader Medgar Evers, who was killed in his own driveway in 1963.
Mississippi Civil|museum|Eight galleries on the fight for civil rights in Mississippi. Plan on a few hours.
GRAMMY|museum|Hands-on music exhibits in the Delta, where the blues began.
Walter Anderson|museum|Bright paintings of the coast, and a whole room with painted walls.
Mississippi Aquarium|fun|Dolphins, sharks and river life near the Gulfport beach.
"""
W["TN"] = """
Lost Sea|-|already on the map
Great Smoky|park|The most visited national park in the country: misty ridges, bears and old cabins. There's no entrance fee.
Big South Fork|park|River gorges, sandstone arches and an old mining town.
Rock Island|water|Waterfalls pouring out of a gorge wall, and swimming holes below.
Cumberland Mountain|park|A stone bridge and dam from the 1930s, with a restaurant by the lake.
Ozone Falls|water|A 110-foot waterfall just a few minutes off Interstate 40.
Bald River|water|A 90-foot waterfall you can see from the road.
Foothills Parkway|road|Wide-open views of the Smokies, with far less traffic than the park.
Cherohala|road|A mountain road with more than a mile of climb, from Tellico Plains into North Carolina.
Lookout Mountain|park|Views over Chattanooga, with Rock City, Ruby Falls and a steep old railway to the top.
Roan Mountain|park|Cool trails and wild rhododendron gardens, best in June.
Shiloh|hist|One of the first huge battles of the Civil War, now a quiet park by the Tennessee River.
Andrew Johnson|hist|The home, tailor shop and grave of the 17th president.
The Hermitage|hist|Andrew Jackson's home and farm, and the story of the people enslaved there.
Stones River|hist|A Civil War battlefield you can drive, walk or bike, near Murfreesboro.
Tennessee Aquarium|fun|River otters, sharks and penguins on the Chattanooga riverfront.
"""
W["MO"] = """
Ozark National|water|Clear, cold rivers for floating, and some of the biggest springs in the country.
Meramec State|park|Caves, river floats and camping an hour from St. Louis.
Grand Falls|water|A wide, low waterfall on Shoal Creek, right beside the road in Joplin.
Mina Sauk|water|Missouri's tallest waterfall. The hike is rocky, and it runs best after rain.
Rocky Falls|water|Water slides down pink rock into a swimming hole.
Hickory Canyons|park|Short trails to sandstone cliffs, ferns and small waterfalls.
Lake of the Ozarks|water|A giant lake for boating, with shops and lakeside places to eat.
Taum Sauk|park|The highest point in Missouri, with rocky open views.
Katy Trail|park|Bike an old railroad along the Missouri River. Rocheport is a pretty spot to start.
Ozark Mountain|road|A short drive over the hills around Branson, with big overlooks.
Castlewood|park|Bluffs high above the Meramec River, close to St. Louis.
Table Rock|water|A clear lake by Branson for swimming, boats and fishing.
Wilson|hist|A Civil War battlefield with a driving loop, near Springfield.
Harry S|hist|The plain white house where President Truman lived most of his life.
Ste. Genevieve|hist|French log houses from the 1700s, in Missouri's oldest town.
Laura Ingalls|museum|The farmhouse where she wrote the Little House books, with Pa's fiddle. Closed in winter.
"""
W["AR"] = """
Blanchard|-|closed (checked 12/13)
Cedar Falls|water|The state's best-known waterfall, 95 feet tall. It's a steep hike down and back up.
Hemmed-In|water|A 209-foot waterfall deep in the Buffalo River country. It's a long, hard hike, so bring water.
Haw Creek|water|A wide, low waterfall and swimming hole beside a small forest campground.
Triple Falls|water|Three streams of water side by side, a very short walk from the gravel road.
Whitaker|-|already on the map
Arkansas Grand Canyon|drive|Pull off Highway 7 near Jasper for the biggest view in the Ozarks.
Scenic Highway 7|road|The state's prettiest drive, over the Ozarks and the Ouachitas.
Queen Wilhelmina|park|A mountaintop lodge up in the clouds, with a view in every direction.
Pea Ridge|hist|A quiet Civil War battlefield with a driving loop and the rebuilt Elkhorn Tavern.
Arkansas Post|hist|Where the French first settled in Arkansas, now a quiet park between bayous.
Historic Washington|hist|A whole town from the 1800s, with a blacksmith shop and old homes to walk through.
Thorncrown|-|closed (checked 12/13)
"""
W["OK"] = """
Black Mesa|park|The highest spot in Oklahoma, out where three states meet. The stars at night are something.
Alabaster|cave|A cave of pink and white alabaster rock, with bats in summer.
Robbers Cave|park|Sandstone cliffs and the cave where outlaws are said to have hidden.
Little Niagara|water|A spring-fed swimming hole with a little waterfall, in the trees at Sulphur.
Medicine Park|town|A tiny town built of round red stones, with a swimming hole right in the middle.
Lake Eufaula|water|The biggest lake in Oklahoma, for boats, bass and beaches.
Mount Scott|park|Drive to the top for a view over the lakes and the buffalo country.
Great Salt Plains|odd|Dig for crystals in a flat white salt field. Digging is open spring to fall.
Lake Tenkiller|water|One of the clearest lakes around, good for swimming and scuba diving.
Washita|hist|Where the Army attacked Black Kettle's sleeping Cheyenne village in 1868.
Fort Gibson|hist|A rebuilt log fort from the 1820s, with stone buildings on the hill.
Cherokee National|museum|The old Cherokee capitol building, now a museum of the Cherokee story.
Spiro Mounds|hist|Earth mounds from a Native city about a thousand years old.
Pops|odd|A giant lit-up soda bottle on Route 66, with hundreds of kinds of pop inside.
Oklahoma Route 66|museum|Walk through the road's story, decade by decade, with the music and the cars.
"""
W["TX"] = """
Guadalupe Mountains|park|The highest peaks in Texas, with bright red maples in a hidden canyon each fall.
Enchanted Rock|-|already on the map
Caprock|park|Red canyons where the state bison herd walks right past you.
Gorman Falls|water|A tall waterfall over mossy rock, at the end of a hot, rocky trail in Colorado Bend park.
Pedernales|water|Water pours over wide stone steps. Swim only where the signs say it's fine.
McKinney Falls|water|Two small waterfalls and swimming holes, inside Austin.
Balmorhea|-|closed (checked 12/13)
Davis Mountains|road|A 75-mile loop through the mountains, past the big telescopes at McDonald Observatory.
Padre Island|beach|The longest wild barrier island in the world. Baby sea turtles are let go here in summer.
Willow City|road|A narrow ranch road that's famous for bluebonnets in April.
Santa Elena|park|Canyon walls 1,500 feet high, with the Rio Grande running between them.
River Road|road|One of the best drives in Texas, hugging the Rio Grande between Lajitas and Presidio.
San Antonio Missions|hist|Four Spanish churches from the 1700s, still in use, linked by a river trail.
Fort Davis|hist|A frontier Army post where Black soldiers served, with restored barracks.
San Jacinto|hist|Where Texas won its independence in 1836, under a monument taller than Washington's.
Texas State Capitol|hist|A pink granite capitol with free tours and a whispering spot under the dome.
Fort Worth|fun|Longhorns walk down the brick street every day. Shops and steaks all around.
Marfa Lights|odd|A roadside stop where people watch for strange lights on the desert at night.
"""
W["FL"] = """
Biscayne|beach|A national park that's almost all water. See the reefs by boat, kayak or snorkel.
Big Cypress|park|Alligators by the roadside boardwalk and miles of wild cypress swamp.
Paynes Prairie|park|A huge open prairie with wild horses, bison and lots of alligators.
Overseas Highway|road|Drive over the ocean, bridge after bridge, for 113 miles to Key West.
Canaveral|beach|Miles of beach with no buildings, next door to the rocket launch pads.
Grayton Beach|beach|White dunes and a rare lake right behind the beach.
Sanibel Lighthouse|beach|An 1884 lighthouse and one of the best shell beaches in the country.
Fort Pickens|hist|A big brick fort on white sand, where Geronimo was once held.
Edison and Ford|hist|The winter homes of Thomas Edison and Henry Ford, side by side, with Edison's lab.
Ernest Hemingway|hist|The writer's Key West home, full of six-toed cats.
Walt Disney World|fun|Four theme parks, two water parks and a lot of walking. Plan a full day for each.
Ringling|museum|A circus museum, a palace by the bay and a big art collection, all in one place.
St. Augustine Alligator|fun|Every kind of crocodile and alligator there is, plus a zip line over them.
"""
W["GA"] = """
Cloudland|park|A deep canyon with two waterfalls at the end of a lot of stairs.
Tallulah|park|A gorge almost 1,000 feet deep, with a swinging bridge over the river.
Providence Canyon|park|Georgia's little Grand Canyon: pink, orange and white walls.
Okefenokee|park|Take a boat through a huge black-water swamp full of alligators.
Cumberland Island|beach|Wild horses, mansion ruins and empty beach. You get there by ferry, so book ahead.
Amicalola|water|One of the tallest waterfalls in the Southeast, with stairs beside it.
Anna Ruby|water|Two waterfalls side by side, at the end of a short paved path.
Toccoa Falls|water|A 186-foot waterfall you reach on an easy path, on a college campus.
Minnehaha|water|A pretty stair-step waterfall on a short trail near Lake Rabun.
High Falls|water|A wide waterfall on the river, close to Interstate 75.
Brasstown|park|The highest spot in Georgia. On a clear day you can see four states.
Richard B|road|A mountain loop past overlooks and trailheads, north of Helen.
Lookout Mountain|park|Rock City's gardens and overlook, high above Chattanooga.
Driftwood|beach|Big bleached trees lying on the sand. Go at sunrise and low tide.
Fort Mountain|park|A strange old stone wall on a mountaintop, with a lookout tower and lake.
Ocmulgee|hist|Giant earth mounds, and a ceremony room with a floor a thousand years old.
Martin Luther|hist|Dr. King's birth home, his church and his tomb, all within a block or two.
Andersonville|hist|The Civil War prison camp where almost 13,000 men died, and the museum for all prisoners of war.
Fort Pulaski|hist|A brick fort with a moat, and the holes cannon fire left in its walls.
Callaway|park|Azaleas in spring, a butterfly house, a beach, and lights at Christmas.
Helen Alpine|-|already on the map
Booth|museum|A very big collection of Western art, and letters from every president.
"""
W["SC"] = """
Congaree|park|A boardwalk under some of the tallest trees in the East. Fireflies blink together in May.
Hunting Island|beach|A wild beach with a lighthouse and fallen palms.
Huntington Beach|beach|Quiet beach, alligators by the causeway, and a Spanish-looking castle by the sea.
Table Rock|park|A bare granite mountain over a lake, with a hard hike to the top.
Jones Gap|park|A cool green valley with a trout river and waterfall trails.
Raven Cliff|water|A 400-foot waterfall you see from a platform at the end of a two-mile trail.
Issaqueena|water|A 100-foot waterfall just steps from the road, beside an old railroad tunnel.
Spoonauger|water|A 50-foot waterfall on a short trail near the Chattooga River.
Twin Falls|water|Two waterfalls that meet at the bottom, on an easy quarter-mile walk.
Lake Jocassee|water|A deep, clear mountain lake where waterfalls drop right into the water.
Caesars Head|park|A rock lookout over the foothills. Thousands of hawks pass by each September.
Blue Ridge|drive|Where the mountains drop to the foothills. Scenic Highway 11 runs along the bottom.
Hilton Head|beach|Wide, hard-packed beaches you can ride a bike on.
Edisto Beach|beach|A quiet beach for shells, with shady campsites.
Botany Bay|beach|A beach of driftwood trees and shells. Look, but leave the shells there. Closed Tuesdays.
Charleston Historic|town|Cobblestones, church steeples and grand old homes, down to the harbor.
Fort Sumter|hist|Where the Civil War started. You ride a boat out to the fort.
Cowpens|hist|The field where Americans beat the British in under an hour in 1781.
Ninety Six|hist|A star-shaped dirt fort from the Revolution, still in good shape.
Reconstruction|hist|Where freed people built schools and towns after the Civil War, around Beaufort.
Patriots Point|museum|Climb all over the aircraft carrier Yorktown, with a destroyer alongside.
South Carolina Aquarium|fun|A two-story ocean tank and a sea turtle hospital, on the harbor.
Falls Park|park|A waterfall in the middle of downtown Greenville, under a curved footbridge.
Myrtle Beach Boardwalk|fun|Arcades, a giant wheel and ice cream, a mile or so along the ocean.
"""
W["NC"] = """
Great Smoky|park|Elk in the fields at Cataloochee and Cherokee, and the road over the top at Newfound Gap.
Cape Hatteras|beach|Seventy miles of open beach, three lighthouses and wild wind.
Jockey|beach|The tallest sand dunes in the East. Fly a kite, roll down, watch the sunset.
Hanging Rock|park|Cliff-top views and waterfalls, with a lake for swimming.
Linville Gorge|park|One of the deepest, wildest canyons in the East. The trails are rough.
Linville Falls|water|A roaring waterfall at the top of the gorge, with several overlooks.
Looking Glass|water|A 60-foot waterfall right beside the road near Brevard.
Dry Falls|water|Walk behind a 75-foot waterfall and stay mostly dry.
Whitewater|water|A 411-foot drop, one of the tallest waterfalls in the East. Stay on the path.
Triple Falls|water|Three drops in a row, seen in The Hunger Games.
Blue Ridge Parkway|-|already on the map
Grandfather|park|Walk a swinging bridge a mile above the sea. Bears and otters live here too.
Chimney Rock|park|Stairs or an elevator up a giant rock, over Lake Lure and the gorge.
Mount Mitchell|park|The highest mountain east of the Mississippi, and you can drive almost to the top.
Cape Lookout|beach|Wild horses, a diamond-patterned lighthouse and no bridge. Go by ferry.
Wright Brothers|hist|The very spot where the first airplane flew, in 1903.
Fort Raleigh|hist|Where England's lost colony vanished. An outdoor play tells the story in summer.
Old Salem|hist|A living town from the 1700s, with bakers, gardens and Moravian cookies.
Guilford|hist|A Revolutionary War battlefield with trails and statues, in Greensboro.
Fort Fisher|hist|Sand walls of a huge Civil War fort, right by the ocean.
North Carolina Zoo|fun|One of the largest zoos in the world, with room for elephants to roam.
Battleship|museum|Explore nine levels of a World War II battleship across from downtown Wilmington.
North Carolina Transportation|museum|Ride a train and see old engines in a giant railroad shop.
International Civil|museum|The lunch counter where four students sat down in 1960 and changed the country.
"""
W["KY"] = """
Red River|park|Sandstone cliffs, more than 100 arches, and rock climbers from all over.
Natural Bridge|park|Walk across a big stone arch. A sky lift can take you up.
Carter Caves|cave|Cave tours, short trails to stone bridges, and a lodge.
Land Between|park|A long wooded strip between two lakes, with bison, elk and stars.
Cumberland Falls|water|A wide waterfall that makes a rainbow by moonlight when the moon is full.
Yahoo Falls|water|The tallest waterfall in Kentucky, with a huge rock shelter behind it.
Dog Slaughter|water|A small, pretty waterfall on a shady forest trail.
Eagle Falls|water|A 44-foot waterfall across the river from Cumberland Falls. The trail floods in high water.
Lake Cumberland|water|A giant lake known for houseboats and striped bass.
Pine Mountain|park|Kentucky's first state park, with big views and a lodge on the mountain.
Breaks|park|A canyon 1,600 feet deep, on the Virginia line.
Pinnacle|park|Look down on Cumberland Gap and three states. You can drive almost to the edge.
Old Frankfort|road|Stone fences, horse farms and big trees between Lexington and Frankfort.
Big South Fork|park|Ride an old coal railroad down to a mining camp by the river.
Abraham Lincoln|hist|Where Lincoln was born. A small cabin stands inside a marble building.
Fort Boonesborough|hist|Daniel Boone's fort, rebuilt, with blacksmiths and candle makers at work. The fort closes for the winter.
Perryville|hist|Kentucky's biggest Civil War battle was fought on these quiet hills.
Shaker Village|hist|A whole Shaker town with stone buildings, farm animals and rooms for the night.
My Old Kentucky|hist|The brick mansion behind the famous song, with guides in period dress.
National Corvette|museum|Corvettes from 1953 on, and the cars a sinkhole swallowed in 2014.
Louisville Slugger|museum|See bats being made, and take home a tiny one. A giant bat leans on the building.
Kentucky Horse|fun|Meet champion horses and ride a little, in the heart of horse country.
Ark Encounter|fun|A wooden ark as big as the one in the Bible, with animals and exhibits.
"""
W["VA"] = """
Grayson|park|Wild ponies wander among rocky mountaintop meadows.
Natural Bridge State|park|Walk under a stone arch 200 feet high that George Washington once visited.
Great Dismal|park|A big, dark swamp with bears, birds and boardwalks. Freedom seekers once hid here.
First Landing|beach|Calm bay beach and cypress trails, where the Jamestown settlers first came ashore.
Crabtree|water|A long chain of waterfalls dropping over 1,000 feet. The first one is near the parking lot.
Dark Hollow|water|The closest waterfall to Skyline Drive. It's short, but steep coming back.
Whiteoak|water|Six waterfalls on one long mountain hike.
Great Falls|water|The Potomac River crashing through rocks, close to Washington, DC.
Cascades|water|A 69-foot waterfall at the end of a pretty two-mile creek trail.
Skyline Drive|road|105 miles along the top of the Blue Ridge, with 75 overlooks.
Blue Ridge Parkway|road|Slow curves, split-rail fences and Mabry Mill, through southwest Virginia.
McAfee|park|The most photographed spot on the Appalachian Trail. It's about 8 miles round trip.
Chesapeake Bay|road|Drive 17 miles over and under the open water.
Chincoteague|beach|Wild ponies and a wide, clean beach at Assateague.
Historic Jamestowne|hist|The real spot where England's first lasting colony began in 1607, still being dug up.
Yorktown|hist|Where the British gave up and the Revolution was won.
Monticello|hist|Thomas Jefferson's home on the hill, his gardens, and the people enslaved there.
Appomattox|hist|The village where Lee surrendered to Grant in 1865.
Virginia Museum|museum|A world-class art museum in Richmond, free every day, with jeweled Fabergé eggs.
Virginia Safari|fun|Drive through while deer, zebras and camels stick their heads in the window.
Steven F|museum|A space shuttle and a Blackbird spy plane in one giant hangar, near Dulles airport.
Busch Gardens|fun|Big coasters in a park made to look like old Europe.
"""
W["WV"] = """
New River Gorge|park|A deep green gorge with overlooks, whitewater and one very famous bridge.
Dolly Sods|park|High, windy meadows and bogs that look more like Canada. The road in is gravel.
Seneca Rocks|park|A tall, thin blade of rock over the valley. The trail up has a platform near the top.
Canaan Valley|park|A high, cool valley for skiing in winter and deer watching all year.
Lost River|park|Quiet cabins, trails and an overlook called Cranny Crow.
Sandstone|water|The New River's widest waterfall, with a boardwalk across the islands.
Cathedral Falls|water|A tall waterfall in a rock bowl, a minute's walk from Highway 60.
Kanawha|water|A wide, loud river waterfall you can see from the roadside.
Highland Scenic|road|A quiet drive over high ridges, with bogs and overlooks along the way.
Coopers Rock|park|A stone overlook high above the Cheat River, near Morgantown.
Spruce Knob|park|The highest spot in West Virginia, with wind-bent trees and a stone tower.
Grandview|park|The best look at the big horseshoe bend in the New River.
Hawks Nest|park|Look straight down on the gorge, then ride the tram to the river.
Blennerhassett|hist|Take a sternwheeler to an island with a rebuilt mansion and a spy story.
Pricketts Fort|hist|A log fort like the settlers used, with craftspeople at work in season.
Carnifex|hist|A small Civil War battlefield on the rim of the Gauley River gorge.
West Virginia Independence|hist|The building where West Virginia split from Virginia in the Civil War.
Cass Scenic|fun|Old steam engines push the train up the mountain, just like the logging days.
Lost World|cave|A cave with a huge main room and tall stone columns. You walk it at your own pace.
Green Bank|museum|A moving radio telescope taller than the Statue of Liberty. Phones don't work here, on purpose.
Trans-Allegheny|hist|A giant stone asylum from the 1800s, with history tours and ghost tours. Closed in winter.
The Greenbrier|hist|A grand old hotel with a secret Cold War bunker you can tour.
"""
W["IL"] = """
Garden of the Gods|park|Strange sandstone towers over the forest, on an easy quarter-mile path.
Matthiessen|water|Canyons and waterfalls next door to Starved Rock, with fewer people.
Shawnee|park|Rock bluffs, trails and little waterfalls at the bottom tip of Illinois.
Illinois Beach|beach|Miles of natural Lake Michigan shore, with dunes and trails.
Waterfall Glen|park|A ten-mile loop trail and a small waterfall, in the Chicago suburbs.
Burden Falls|water|A forest waterfall that's best in spring, after rain.
Ferne Clyffe|park|Big rock shelters and a tall, thin waterfall that comes alive after rain.
Kinkaid|water|A clear lake with coves, and a spillway that makes a long stair-step waterfall.
Lake Michigan|water|Eighteen miles of path, beaches and skyline views along the lake.
Great River|road|River bluffs, eagles in winter and little towns, from Alton up to Grafton.
Mississippi Palisades|park|Steep cliffs high above the Mississippi River.
Cave-in-Rock|cave|A huge cave in the river bluff where pirates and outlaws once hid.
Pere Marquette|park|River overlooks, a stone lodge, and bald eagles in January.
Chicago Riverwalk|town|Walk by the water under the skyscrapers, with boats, snacks and places to sit.
Lincoln Home|hist|The only house Abraham Lincoln ever owned, on a street kept like the 1860s.
Cahokia|hist|Climb the biggest earth mound in the country, left by a city from 900 years ago.
Pullman|hist|A whole town built for railroad car workers, and the strike that changed Labor Day.
Nauvoo|hist|An old Mormon town on the river, with wagon rides and craftspeople.
Ulysses|hist|The house Galena gave General Grant when he came home from the Civil War.
Art Institute|museum|American Gothic, Van Gogh and Monet, all under one roof with the stone lions out front.
Museum of Science|museum|A captured German submarine, a coal mine and a tornado, all indoors.
Route 66 Hall|museum|Old signs and stories of Route 66, and a giant painted shield to take a picture with.
World's Largest Catsup|odd|A 170-foot ketchup bottle that's really a water tower.
Anderson|park|Ponds, waterfalls and quiet paths in one of the best Japanese gardens in the country.
"""
W["IN"] = """
Turkey Run|park|Climb ladders through narrow rock canyons, after a walk over a swinging bridge.
Brown County|park|Hills, overlooks and Indiana's best fall color.
Clifty|water|Canyon trails to four waterfalls, close to the pretty river town of Madison.
Spring Mill|hist|A pioneer village with a working mill, cave boat rides and a space capsule.
Cataract|water|Two wide waterfalls on Mill Creek, beside a red covered bridge.
McCormick|park|Indiana's first state park, with a canyon, a small waterfall and a cave.
Salamonie|park|Quiet forest trails along the river, and bald eagles in winter.
France Park|water|A waterfall, an old quarry for swimming, and campsites.
Patoka|water|A big lake with a beach, houseboats and bald eagles.
Ohio River|road|Follow the big river past old towns and wineries, across southern Indiana.
Indiana Dunes|beach|Climb three giant dunes, then swim in Lake Michigan.
Muscatatuck|park|An easy drive to see cranes, river otters and thousands of ducks.
Chain O'Lakes|water|Paddle through a string of small lakes joined by narrow streams.
Potato Creek|park|Bike trails, a lake beach and campsites, near South Bend.
George Rogers|hist|A round stone memorial where Clark took a fort from the British in 1779.
Lincoln Boyhood|hist|The farm where Abraham Lincoln grew up, from age 7 to 21.
Angel Mounds|hist|Earth mounds from a Native town of 900 years ago, on the Ohio River.
Conner Prairie|hist|Step into 1836, talk with the people, and ride a tethered balloon.
Levi Coffin|hist|The home that helped more than 1,000 people escape slavery.
Indianapolis|-|already on the map
Children|museum|The biggest children's museum in the world, with life-size dinosaurs breaking out of the walls.
Holiday World|fun|Wooden coasters, a water park and free soft drinks, in a town called Santa Claus. Open in the warm months.
French Lick|hist|A grand old spring-water hotel, with golf and train rides nearby.
Studebaker|museum|From wagons to sleek cars, plus the carriage Lincoln rode to the theater.
"""
W["IA"] = """
Maquoketa|cave|Thirteen caves on one trail. Some you walk through, some you crawl. Bring a flashlight. The caves close in winter for the bats.
Ledges|park|Sandstone canyon walls, and a road that runs right through the creek. Roads close at times, so check first.
Pikes Peak|park|A 500-foot bluff where the Wisconsin River meets the Mississippi.
Backbone|park|A narrow rocky ridge, trout streams and old stone buildings.
Preparation|park|Wide views over the Loess Hills, strange steep hills made of blown dust.
Dunning|water|A 200-foot waterfall tumbling over mossy rock, a short walk from the road.
Malanaphy|water|A spring that drops straight into the river, on a mile-long trail.
Bridal Veil|water|A thin waterfall on a boardwalk trail, with fossils in the rock.
Siewers|water|One of Iowa's biggest springs, spilling over a stone dam beside the trout hatchery.
Clear Lake|water|A spring-fed lake with a beach, and the ballroom where Buddy Holly played his last show.
Loess Hills|road|A drive through steep grassy hills that look like nowhere else in the country.
Great River|road|River bluffs, locks and little towns along the Mississippi, around Guttenberg.
Effigy Mounds overlooks|-|the same place as Effigy Mounds National Monument
High Trestle|park|A half-mile-long bridge, 13 stories up, lit blue at night. Walk it or bike it.
Burlington|odd|A brick street with so many curves they call it the crookedest in the world.
Herbert Hoover|hist|The tiny cottage where the 31st president was born, and his library.
Effigy Mounds National|hist|Native burial mounds shaped like bears and birds, high over the river.
Living History|hist|Walk from an Ioway village to a 1900 farm, with people working in each.
American Gothic|odd|The real house in the painting. Put on the clothes, hold the pitchfork, take the picture.
Field of Dreams|-|already on the map
National Mississippi|-|already on the map
Grotto|odd|A priest spent over 40 years covering these caves with gems and stones.
Iowa 80|museum|Shiny old trucks, next to the biggest truck stop in the world.
Pappajohn|park|Big modern sculptures on the grass in downtown Des Moines. Free to walk.
"""
W["KS"] = """
Little Jerusalem|park|A little canyon land of white and orange chalk, out on the open plains.
Mushroom Rock|odd|Giant stone mushrooms, and a park that's only five acres.
Kanopolis|park|Canyon trails, caves and a lake, in Kansas's first state park.
Geary|water|A 35-foot waterfall below the lake. It needs recent rain.
Chase|water|Three stair-step waterfalls in the Flint Hills, best after rain.
Cowley|water|A 25-foot waterfall near the road, when there's water running.
Elk Falls|water|A small waterfall and an old iron bridge, in a town known for its outhouse tour.
Cheyenne Bottoms|park|A giant marsh where birds by the thousands stop on their way north and south.
Flint Hills|road|Tall grass as far as you can see, and almost no trees.
Gypsum Hills|road|Red hills and flat tops that look more like New Mexico.
Castle Rock|odd|A chalk tower standing alone on the prairie. Dirt roads, so go when it's dry.
Wilson|water|The clearest lake in Kansas, with rocky shores and a top mountain bike trail.
Konza|park|Walk through wild tallgrass prairie, pretty in every season.
Brown v|hist|The school at the center of the 1954 case that ended separate schools. Free.
Fort Larned|hist|One of the best-kept frontier Army forts, right on the Santa Fe Trail.
Nicodemus|hist|A town started by freed people from Kentucky in 1877. Families still live here.
Boot Hill|museum|Dodge City's old Front Street, with gunfight shows in summer.
Eisenhower|museum|Ike's boyhood home, his museum and his resting place.
Strataca|odd|Ride an elevator 650 feet down into a real salt mine.
World's Largest Ball|odd|A giant ball of twine that people still add to.
Museum of World|museum|Dinosaurs, mummies and a piece of the Berlin Wall, in Wichita.
Sedgwick|fun|A big zoo with a large elephant home and a walk through Africa.
"""
W["MI"] = """
Isle Royale|park|A wild island in Lake Superior with moose and wolves. Boats go from spring to fall. The park closes from November to mid-April.
Porcupine|park|Old forest, Lake Superior shore and the famous Lake of the Clouds.
Ludington|beach|Dunes, two lakes and a walk along the beach to a striped lighthouse.
Tahquamenon|water|A giant waterfall the color of root beer.
Bond Falls|water|A wide waterfall with boardwalks all around it.
Munising|water|A 50-foot waterfall at the end of an easy paved path. The viewing decks have been closed since a 2025 washout, so check first.
Agate Falls|water|A wide stair-step waterfall under an old railroad bridge.
Kitch-iti-kipi|water|Pull yourself across a huge clear spring on a raft, and look 40 feet down.
Tunnel|road|A narrow road under arching trees, with Lake Michigan below.
Brockway|drive|The best view in the Keweenaw, over Copper Harbor and Lake Superior.
Pierce|drive|A seven-mile loop with views over the dunes and the lake. Open spring to fall.
Mackinac Bridge|drive|Five miles across, between Michigan's two halves. Best seen from the parks at each end.
Point Betsie|beach|A pretty 1858 lighthouse right on the beach. The inside opens in summer.
Fort Mackinac|hist|White stone walls above the harbor, with soldiers firing the cannon. Closed in winter.
Henry Ford|museum|The bus Rosa Parks rode, the chair Lincoln sat in, and a whole village next door.
Keweenaw|hist|Copper mines and grand old mining towns, way up north.
Motown|museum|Stand in the little studio where the Supremes and the Temptations sang.
River Raisin|hist|A War of 1812 battlefield, and what it meant for the Native nations.
Frankenmuth|town|A German-style town with chicken dinners and a giant Christmas store.
Frederik|park|Gardens and big sculptures, with butterflies in March and April.
Detroit Institute|museum|Diego Rivera's giant wall paintings of the auto plants, and a Van Gogh.
Soo Locks|odd|Watch ships as long as three football fields rise and drop 21 feet.
Great Lakes Shipwreck|museum|The bell of the Edmund Fitzgerald, at a lonely lighthouse on Lake Superior. Closed in winter.
"""
W["MN"] = """
Boundary Waters|park|A thousand lakes and no motors on most of them. You need a permit to camp.
Itasca|park|Walk across the Mississippi River on stones, right where it starts.
Jay Cooke|park|A swinging bridge over a rocky, roaring river.
Blue Mounds|park|Pink cliffs, prairie flowers and a herd of bison.
Gooseberry|water|Five waterfalls close to the road, on the way up the North Shore.
High Falls|water|Minnesota's tallest waterfall, 120 feet, right on the Canada line.
Minnehaha|water|A 53-foot waterfall inside Minneapolis. It freezes into blue ice in winter.
Tettegouche|park|Cliffs over Lake Superior, waterfalls and quiet inland lakes.
Minneopa|water|Two waterfalls, one above the other, and bison you can see from your car.
North Shore|road|One of the prettiest drives in the country, along Lake Superior to Canada.
Gunflint|road|A forest road past lakes and lodges. Watch for moose.
Palisade Head|drive|Drive up to a high cliff over Lake Superior. Mind the edge.
Great River Bluffs|park|Short trails to lookouts high over the Mississippi.
Pipestone|hist|Native people still dig red stone for pipes here, as they have for centuries.
Grand Portage|hist|A fur trading post on Lake Superior, with people in 1700s dress.
Historic Fort|hist|A stone fort where two rivers meet, with Dakota, Black and soldier stories.
Jeffers|hist|Thousands of pictures cut in rock on the prairie, some 7,000 years old. Closed in winter.
Mill City|museum|Inside a burned-out flour mill by the river. Ride the Flour Tower.
Aerial Lift|odd|Watch the whole bridge rise to let giant ships in. It's free.
Spam|odd|A free museum all about canned meat, and funnier than you'd think.
Paul Bunyan|odd|Two giant statues by the lake in Bemidji, there since 1937.
Minnesota Landscape|park|Miles of gardens and a drive through the trees, lovely in fall.
"""
W["OH"] = """
Cuyahoga|park|Waterfalls, an old canal path and a train, between Cleveland and Akron.
Mohican|park|A river gorge, a fire tower, and canoe trips from Loudonville.
Maumee Bay|beach|A lake beach, a lodge and a long boardwalk through the marsh.
John Bryan|park|A limestone gorge with a bright green river, near Yellow Springs.
Brandywine|water|A 60-foot waterfall with a boardwalk, one of Ohio's best.
Ash Cave|water|A giant rock shelter with a thin waterfall. The path is flat and paved.
Cedar Falls|water|A waterfall at the end of a deep, shady gorge in the Hocking Hills.
Hayden Falls|water|A 35-foot waterfall hidden inside Columbus, with stairs down to it.
Chagrin|water|A waterfall right in the middle of a pretty town, with popcorn and ice cream above it.
Lake Erie|road|Lighthouses, beaches and bird marshes along the top of Ohio.
Marblehead|beach|A white lighthouse from 1822, still shining over Lake Erie.
Headlands|beach|Ohio's longest natural beach, with a lighthouse at the end.
Great Seal|park|Steep hills so pretty they're on the state seal.
The Wilds|fun|Rhinos and giraffes roam old mine land. You ride through on a safari bus.
Hopewell|hist|Giant Native earthworks built 2,000 years ago, now a World Heritage Site.
Dayton Aviation|hist|The Wright brothers' bicycle shop and the field where they learned to really fly.
Perry's|hist|A column 352 feet tall on an island in Lake Erie. Take the ferry.
James A|hist|The home of the 20th president, who ran for office from his own front porch.
Serpent Mound|hist|A giant snake made of earth, a quarter mile long. Climb the tower to see it whole.
National Museum|museum|Hundreds of aircraft and a walk through presidents' planes. Free, and it takes all day.
Pro Football|museum|Bronze faces of the greats, and the Super Bowl rings, in Canton.
Cincinnati Museum|museum|Dinosaurs and a cave, inside a beautiful 1933 train station.
"""
W["WI"] = """
Apostle|park|Red cliffs, sea caves and lighthouses on Lake Superior. See them by boat or kayak.
Devil|park|A lake between tall purple cliffs, with steep trails up both sides.
Peninsula|park|Beaches, bike trails and a lookout tower, in Door County.
Kohler-Andrae|beach|A cord-and-board walk over Lake Michigan sand dunes.
Chequamegon|park|A million and a half acres of north woods, with lakes, trails and quiet roads.
Pattison|water|Wisconsin's tallest waterfall, 165 feet, with water the color of tea.
Amnicon|water|Waterfalls and a little covered bridge, all close together.
Copper Falls|water|Black rock, red clay and two loud waterfalls.
Big Falls|water|A wide river waterfall with sandy spots to wade, near Eau Claire.
Willow River|water|A wide stair-step waterfall you can stand in, near Hudson.
Door County|road|Lighthouses, cherry orchards and harbor towns, up one side and down the other.
Great River|road|Two hundred fifty miles of bluffs and river towns along the Mississippi.
Rib Mountain|park|A very old, very hard hill with a lookout tower and rocky trails.
Gibraltar|park|A short climb to a cliff over farm fields and the Wisconsin River.
Cave Point|water|Waves boom into little caves in the rock. Bring a camera.
Taliesin|hist|Frank Lloyd Wright's own home, on a green hillside. Tours run in the warm months.
Old World|hist|Old farmhouses from many countries, with animals and cooking, all outdoors.
Aztalan|hist|Flat-topped earth mounds left by a Native town about 900 years ago.
Villa Louis|hist|A rich fur-trading family's home from the 1800s, with most of its own furniture. Closed in winter.
Circus World|fun|Bright old circus wagons, and a real circus show in summer. Open in the warm months.
EAA|museum|More than 200 airplanes, home of the huge summer fly-in.
National Railroad|museum|Climb up by a Big Boy, one of the largest steam engines ever made.
"""
W["NE"] = """
Scotts Bluff|park|Drive or hike up the giant bluff the wagon trains steered by.
Chadron State|park|Pine-covered hills, cabins and trails, in Nebraska's first state park. There was a big fire in 2026, so check first.
Toadstool|odd|Rocks that look like toadstools, way out on a gravel road. Take water.
Wildcat|park|Rocky pine hills, with bighorn sheep and a nature center.
Niobrara|water|A fine river to float by canoe or tube, past cliffs and springs.
Smith Falls|water|Nebraska's tallest waterfall, near 65 feet, on a short boardwalk.
Fort Falls|water|A 45-foot waterfall on a short, steep trail in the wildlife refuge.
Snake River Falls|water|A wide, strong waterfall in the Sandhills, on private land with a small fee.
Fort Niobrara|park|Drive through a refuge where bison and elk roam.
Lake McConaughy|beach|White sand beaches at Nebraska's biggest lake.
Sandhills|road|Grassy sand dunes rolling on for miles, with windmills and little lakes.
Pine Ridge|park|A long line of piney bluffs across the top corner of the state.
Ponca|park|Bluffs over a wild stretch of the Missouri River, with cabins.
Platte River|park|A small waterfall, cabins and a lookout tower, between Omaha and Lincoln.
Homestead|hist|One of the first pieces of free land the government gave to settlers, with tall prairie grass.
Agate|hist|Bones of strange old animals, and Lakota gifts given to a rancher friend.
Fort Robinson|hist|The old Army post where Crazy Horse died. You can sleep in the officers' homes. Parts may be closed after the 2026 fire, so check first.
Fort Kearny|hist|A fort on the Oregon Trail. Cranes fill the river here in March.
Pony Express|hist|A real Pony Express cabin, moved into a park in town.
Strategic Air|museum|Cold War bombers and a spy plane, under one giant roof.
The Archway|museum|A museum in a bridge right over Interstate 80, about the trails west.
Stuhr|hist|A whole 1890s railroad town to stroll, in Grand Island.
"""
W["ND"] = """
Little Missouri|park|Rough, beautiful badlands best seen from a horse.
Lake Metigoshe|water|A wooded lake by the Canada line, for canoes and snow trails.
Turtle River|park|A shady river valley with trout, cabins and bike trails.
Cross Ranch|park|One of the last wild stretches of the Missouri River, with yurts to rent.
Mineral Springs|water|North Dakota's only real waterfall. It's small, on a pretty woods trail.
Lake Sakakawea|water|A huge lake behind Garrison Dam, known for walleye and salmon.
Lake Ashtabula|water|A long, narrow lake in the hills, for fishing and boats.
Devils Lake|water|The state's largest natural lake, and one of the best spots for perch.
Audubon|park|An eight-mile drive past ducks, geese and pelicans.
Painted Canyon|drive|Pull off Interstate 94 and look out over miles of striped badlands.
Killdeer|road|A drive between mountains, badlands and the big lake.
Sheyenne|road|Follow the winding river past old bridges and farms.
Pembina|park|The deepest river valley in the state, with trails for hiking and riding.
Sully Creek|park|A small camp on the Little Missouri, at the start of the Maah Daah Hey Trail.
Fort Union|hist|A fur trading post with white walls, rebuilt on the Missouri River.
Knife River|hist|Where Sacagawea was living when Lewis and Clark came through.
Fort Abraham|hist|Custer's last home before the Little Bighorn, and round earth lodges by the river.
Chateau|hist|The hunting lodge of a French nobleman who built Medora.
Fort Totten|hist|Old brick Army buildings that later became a hard boarding school for Native children. Closed in winter.
International Peace|park|Walk back and forth between two countries in one garden. Bring your ID.
North Dakota|museum|Dinosaurs, a mammoth and a rare mummified duckbill. Free.
World's Largest|odd|A 26-foot concrete buffalo on a hill in Jamestown.
Fargo Air|museum|Old warplanes, many still flying, at the Fargo airport.
"""
W["SD"] = """
Wind Cave|cave|A long cave with rock like honeycomb, and bison on the prairie above.
Jewel Cave|cave|One of the longest caves in the world, with sparkling crystal walls.
Palisades|park|Pink rock cliffs over a quiet creek, near Sioux Falls.
Spearfish Falls|water|A short walk down to a waterfall across from the lodge at Savoy.
Roughlock|water|Wooden walkways beside a lacy waterfall, one of the prettiest in the Black Hills.
Bridal Veil|water|A 60-foot waterfall you can see right from the canyon road.
Falls Park|water|The waterfall Sioux Falls is named for, tumbling over pink rock downtown.
Lake Oahe|water|A lake more than 200 miles long, with some of the best walleye fishing anywhere.
Needles|road|Sharp turns, rock spires and tunnels hardly wider than your car. Closed in winter.
Spearfish Canyon|road|Tall white cliffs on both sides, and gold leaves in late September.
Badlands|road|A slow drive past striped cliffs and prairie dogs, with lots of places to stop.
Peter|road|Curly bridges, and tunnels that frame Mount Rushmore.
Bear Butte|park|A lone mountain that's sacred to the Lakota and Cheyenne. Leave the prayer cloths be.
Minuteman|hist|A real nuclear missile in its silo, and the room where two people held the keys.
Deadwood|town|The Old West town where Wild Bill Hickok was shot. His grave is on the hill.
Fort Sisseton|hist|A well-kept 1864 fort on the prairie, with a big festival each June.
Akta|museum|Lakota art and history, told by Lakota people. Free.
Wall Drug|odd|Free ice water, five-cent coffee, donuts and a roaring dinosaur.
Corn Palace|odd|A building covered in pictures made of corn, new each year.
Crazy Horse|hist|A mountain carving still being made. The face alone is 87 feet tall.
Mammoth|museum|Dozens of mammoths, still in the ground where they died.
Dignity|odd|A 50-foot steel woman with a star quilt, at a rest stop over the Missouri.
"""
W["CT"] = """
Sleeping Giant|park|An easy trail to a stone tower on a mountain shaped like a man lying down.
Hammonasset|beach|Connecticut's longest beach, two miles of it, with a boardwalk.
Talcott|park|A ridge-top trail over the Farmington River valley.
Rocky Neck|beach|A calm, curved beach that's good for little kids.
Macedonia|park|Rocky trails with views into New York's Catskills.
Kent Falls|water|A stair-step waterfall you can climb beside, with a covered bridge at the bottom.
Enders|water|Five small waterfalls on one short trail.
Wadsworth|water|A wide waterfall and a swimming pond, near Middletown.
Chapman|water|A 60-foot waterfall at Devil's Hopyard, dropping over stone steps.
Great Falls|water|Connecticut's biggest waterfall, at its loudest in spring.
Heublein|hist|A tower house on top of the ridge, with a view to Hartford.
Litchfield|road|White steeples, stone walls and fall color on back roads.
Connecticut Route|road|Old farms and village greens, on one of the prettiest roads in New England.
Lighthouse|beach|A beach, an old lighthouse and a 1916 carousel.
Silver Sands|beach|A beach with a sandbar to an island. Only walk it at low tide.
Mark Twain|hist|The house where he wrote Tom Sawyer and Huckleberry Finn.
Roseland|hist|A bright pink 1846 house with its own indoor bowling alley. Open in the warm months.
Weir Farm|park|A painter's farm. Borrow art supplies and try it yourself.
Mystic Aquarium|fun|Beluga whales, sea lions and penguins.
Yale|museum|Van Gogh's Night Café and much more, in a free museum.
Connecticut Science|museum|Nine floors of hands-on science, over the river in Hartford.
Lake Compounce|fun|The oldest amusement park in the country still running, since 1846. Closed in winter.
PEZ|odd|Watch the candy being made, and see the giant dispenser.
"""
W["DE"] = """
Delaware Seashore|beach|Six miles of ocean beach, with a calm bay on the other side.
Trap Pond|park|Paddle among bald cypress trees, farther north than they grow almost anywhere.
White Clay|park|Miles of trails through a green creek valley, near Newark.
Brandywine Creek|park|Meadows, stone walls and an easy river to tube.
Alapocas|park|Rock climbing on an old quarry wall, and wild pawpaw fruit in September.
Bethany|beach|A quiet, family beach town with a small boardwalk.
Killens|fun|A mill pond for canoes, with a water park in summer.
Bombay|park|A 12-mile drive through marsh full of geese, herons and eagles.
Delaware Bayshore|road|Marsh, crab shacks and old river towns on a quiet two-lane road.
Cape May|fun|An 85-minute ferry ride to New Jersey. Watch for dolphins.
Fenwick|beach|Ocean beach with room to spread out, just north of Ocean City.
Lums|water|The state's biggest pond, with boats to rent and a zip line course.
Port Mahon|beach|A bumpy road by the bay where horseshoe crabs come ashore in May and June.
First State|hist|Old New Castle's courthouse and green, where Delaware began.
Fort Delaware|hist|Ride a boat to an island fort that held Civil War prisoners.
Hagley|hist|Where the du Pont family made gunpowder, on a lovely river.
John Dickinson|hist|The boyhood home of a founding father, and the people who were held there.
Zwaanendael|museum|A little Dutch-looking building with shipwreck treasures. Free.
Winterthur|museum|A mansion of 175 rooms of American furniture, with gardens all around.
Air Mobility|museum|Giant cargo planes, some you can walk inside. Free.
Rehoboth|fun|A mile of boardwalk with fries, taffy and old-time rides.
Delaware Art|museum|Pirate paintings by Howard Pyle, and a sculpture garden.
"""
W["ME"] = """
Baxter|park|Maine's tallest mountain and the end of the Appalachian Trail. Book ahead.
Katahdin|park|Wild woods and rivers with a loop road and very dark skies.
Moosehead|water|A giant lake with mountains all around, and moose if you're lucky.
Grafton|park|Short trails to waterfalls and gorges, right off the road.
Moxie|water|A 90-foot waterfall on an easy one-mile path.
Screw Auger|water|Water swirling through smooth, twisting rock, a minute from the car.
Angel Falls|water|A 90-foot waterfall. You cross a stream to reach it, so go when water is low.
Smalls Falls|water|Four waterfalls and colored rock pools, next to a picnic area.
Coos|water|A red-rock canyon where people pan for gold and jump in.
Cadillac|drive|Drive up to see the sunrise first in the country, part of the year. You need a ticket in season.
Height|drive|A roadside view of lakes and mountains that stops everyone.
Pemaquid|beach|The lighthouse on the Maine quarter, above wild striped rock.
Schoodic|park|The quiet side of Acadia, with big waves on pink granite.
Fort Knox|hist|A big granite fort, beside a bridge with a glass room on top. The fort closes for the winter.
Victoria|hist|The fanciest house in Portland, with nearly all its first furniture.
Maine Maritime|museum|A real shipyard, and the outline of the largest wooden ship ever built here.
Saint Croix|hist|Where the French tried to live in 1604. You see the island from shore.
Wadsworth|hist|The boyhood home of the poet Longfellow, in downtown Portland.
Coastal Maine|park|Gardens by the sea, with giant wooden trolls in the woods.
Ogunquit|beach|A paved path along the sea cliffs, a little over a mile.
Owls Head|museum|Old planes and cars that still run. Some go up on show days.
Desert of Maine|odd|A patch of sand dunes in the middle of the woods. Closed in winter.
Farnsworth|museum|Paintings by three generations of Wyeths, in Rockland.
"""
W["MD"] = """
Catoctin|park|Quiet trails and stone overlooks, near the presidents' Camp David.
Patapsco|park|A river, waterfalls and a long swinging bridge, near Baltimore.
Swallow Falls|water|Waterfalls and giant old hemlock trees on one easy loop.
Calvert Cliffs|beach|Hunt for shark teeth on the beach, after a walk of almost two miles.
Muddy Creek|water|Maryland's tallest straight-down waterfall, 53 feet, in Swallow Falls park.
Cunningham|water|A 78-foot waterfall and a swimming lake in the mountains.
Great Falls|water|A walkway over the rapids to a big view of the Potomac.
Gunpowder|park|River trails, tubing and a beach, north of Baltimore.
Deep Creek|water|Maryland's biggest lake, for boats in summer and skiing in winter.
Annapolis|town|Sailboats right up to the main street, with ice cream and crab cakes.
Chesapeake Country|road|Old towns, farms and water views on the Eastern Shore.
Blackwater|park|Eagles by the dozen on a drive through the marsh.
Ocean City|-|already on the map
Sugarloaf|park|A small mountain with short trails and farm views, near Frederick.
Fort McHenry|hist|The flag over this fort gave us The Star-Spangled Banner.
Antietam|hist|The bloodiest single day in American history, on these fields in 1862.
Harriet|hist|The story of Harriet Tubman, in the country where she grew up and led people out.
Historic St. Mary|hist|Maryland's first capital, with a copy of the ship that brought the settlers.
Monocacy|hist|The Civil War battle that bought Washington one more day.
National Aquarium|fun|Sharks, jellies and a rain forest, on Baltimore's harbor.
B&O|museum|Old engines in a giant round building where American railroads began.
Brookside|park|Free gardens, with butterflies in season and lights at Christmas.
Chesapeake Bay|museum|A six-sided lighthouse, boat builders and crabs, in St. Michaels.
"""
W["MA"] = """
Mount Greylock|park|The highest spot in Massachusetts. Drive up in season, and stay the night at the lodge on top.
Myles Standish|park|Ponds, pines and quiet bike paths, near Plymouth.
Halibut Point|park|An old granite quarry full of water, right beside the ocean.
Mohawk Trail State|park|Giant old pines, cabins and a cold river.
Bash Bish|water|A tall split waterfall dropping into a green pool.
Doane|water|Five waterfalls in a row, past old mill walls.
Race Brook|water|A steep hike past a string of waterfalls, in the Berkshires.
Wahconah|water|A 40-foot waterfall a few steps from the parking lot.
Chesterfield|water|The river runs through a 30-foot-high wall of rock. It's an easy stop.
Mohawk Trail|road|A fall-color drive with a hairpin turn and big views, since 1914.
Aquinnah|beach|Red and white clay cliffs over the sea, home of the Wampanoag people.
Cape Cod Rail|park|A flat paved path past ponds, pines and ice cream stops.
Mount Sugarloaf|drive|Drive or walk up for a view over the Connecticut River and the farms.
Nauset|beach|The red and white lighthouse on the potato chip bag.
Minute Man|hist|The bridge where the Revolution's first big fight broke out in 1775.
Plimoth|hist|Step into 1627 with the Pilgrims, and meet Wampanoag people. The Mayflower copy is nearby. Closed in winter.
New Bedford|museum|Whale skeletons overhead, and half a whaling ship you can climb on.
Museum of Fine|museum|Monets, mummies and Paul Revere's silver, in Boston.
MASS|museum|Giant modern art inside old factory buildings.
Norman Rockwell|museum|The paintings everyone knows, in the town where he lived.
Hammond|odd|A real stone castle by the sea, built in the 1920s by an inventor.
Dr. Seuss|museum|Walk right into the books. The big bronze statues are outside.
"""
W["NH"] = """
Franconia|park|The Flume gorge, Echo Lake and a tram, all in one mountain pass.
White Mountain|park|Mountains, moose and waterfalls across the top of the state.
Crawford|park|A steep, wild valley with waterfalls beside the road.
Pawtuckaway|park|A swimming lake and a field of truck-sized boulders.
Odiorne|beach|Tide pools, old bunkers and a small ocean science center.
Arethusa|water|One of New Hampshire's tallest waterfalls, on a hike of about three miles round trip.
Sabbaday|water|A zigzag waterfall on an easy trail off the Kancamagus.
Diana|water|Flat rocks, small falls and pools to wade, on a short easy walk.
Glen Ellis|water|A 64-foot waterfall down a short set of stairs.
Mount Washington|road|Drive to the top of the Northeast, in some of the world's worst weather. Open in the warm months.
Cathedral Ledge|drive|Drive to the top of a 700-foot cliff above North Conway.
Lake Winni|water|A huge lake with islands, boat rides and little towns.
Artist|park|A short, steep climb to the best view of the notch. Go early in fall.
Strawbery|hist|Old houses from many times, side by side in Portsmouth. Closed for part of the winter.
Saint-Gaudens|hist|The home and gardens of a great American sculptor.
Canterbury|hist|A hilltop Shaker village with its first buildings still standing. Closed in winter.
Fort Constitution|-|closed for repairs, seen on Google 12/13
Robert Frost|hist|The farm where the poet wrote, with the stone wall from Mending Wall. Closed in winter.
Castle in|hist|A mountaintop mansion with a giant view over Lake Winnipesaukee. Closed in winter.
Clark|fun|Trained black bears and a steam train, a family stop since 1928. Closed in winter.
Currier|museum|Picasso and Monet in Manchester, and two Frank Lloyd Wright houses to tour.
Polar|cave|Squeeze through caves made by giant fallen boulders. Closed in winter.
"""
W["NJ"] = """
Delaware Water|park|Forty miles of river, waterfalls and mountain trails.
High Point|park|The highest spot in New Jersey, with a tall stone tower on top.
Island Beach|beach|Ten miles of beach with no boardwalk, and foxes in the dunes.
Wharton|park|Canoe tea-colored rivers through the Pine Barrens.
Cape May Point|park|One of the best places in the country to watch birds in fall.
Paterson|water|A 77-foot waterfall in the middle of a city. It once ran the mills.
Buttermilk|water|One of New Jersey's tallest waterfalls, with stairs up the side.
Hacklebarney|park|A cool, rocky river gorge that's nice on a hot day.
Ramapo|park|Lake and ridge trails, with a peek at the New York skyline.
Lake Hopatcong|water|New Jersey's biggest lake, with boats and swimming.
Palisades|drive|High cliffs over the Hudson River, across from New York City.
Cape May Lighthouse|beach|Climb 199 steps for a view over the cape.
Barnegat|beach|Old Barney, a red and white lighthouse. Look for seals in winter.
Skylands|park|A mansion's gardens in the hills at Ringwood, at their best in May.
Liberty|park|The best free view of the Statue of Liberty, and the ferry leaves from here.
Morristown|hist|Where Washington's army lived through its coldest winter.
Thomas Edison|hist|Edison's real lab, with his desk and bottles as he left them.
Washington Crossing|hist|Where Washington's men landed after crossing the icy river on Christmas night.
Historic Cold|hist|A farm village from the 1800s, with craftspeople at work in summer.
Batsto|hist|A ghost town in the pines that once made iron and glass.
Adventure Aquarium|fun|Hippos, sharks and a shaky bridge over the shark tank.
Six Flags|fun|Huge coasters, and a drive-through safari.
"""
W["NY"] = """
Adirondack|park|A park bigger than some states: thousands of lakes, and peaks to climb.
Letchworth|water|Three big waterfalls in a deep gorge, called the Grand Canyon of the East.
Watkins Glen|water|A stone path past 19 waterfalls, and behind some of them. Closed in winter.
Minnewaska|park|A sky-blue lake on top of white cliffs.
Fire Island|beach|Ferry out to dunes, a lighthouse and villages with no cars.
Taughannock|water|A 215-foot waterfall, taller than Niagara, on a flat easy trail.
Kaaterskill|water|A two-step waterfall painters have loved for 200 years.
Ausable|park|A deep sandstone canyon you can walk, raft or climb.
Buttermilk|water|Waterfalls and pools stacked up a hillside, at the edge of Ithaca.
Whiteface|drive|Drive almost to the top of the mountain, then ride an elevator through the rock.
Lake George|water|A long, clear lake with steamboats and a busy summer village.
Thousand|water|Boat rides past tiny islands with castles on them.
Storm King|drive|A narrow road cut into the cliff, high above the Hudson.
Montauk|beach|The end of Long Island, with a lighthouse George Washington ordered.
Statue of Liberty|hist|Ferry to the statue and Ellis Island. Crown tickets sell out early.
Saratoga|hist|The battle that turned the Revolution our way, on a driving loop.
Fort Ticonderoga|hist|A stone fort on Lake Champlain, with cannon fire and gardens. Closed in winter.
Home of Franklin|hist|FDR's lifelong home, his car with hand controls, and his grave in the roses.
Women|hist|Where women first stood up and asked for the vote, in 1848.
Metropolitan|museum|A whole Egyptian temple and two million other things. Pick a few rooms.
Corning|museum|Watch glass being blown, then make your own.
National Baseball|museum|Babe Ruth's bat, Hank Aaron's locker and all the plaques.
The Strong|museum|A museum all about play, with video games and a butterfly garden.
Howe|cave|Ride an elevator down, then take a boat on an underground lake.
"""
W["PA"] = """
Ricketts|water|More than 20 waterfalls on one steep loop trail.
Ohiopyle|park|Whitewater rafting, waterfalls and a natural rock water slide.
Presque|beach|Sandy Lake Erie beaches and good sunsets. Free.
Worlds End|park|A twisty creek valley with a swimming spot and rocky overlooks.
Pine Creek|park|A deep gorge, with overlooks from two parks and a bike trail along the bottom.
Bushkill|water|Eight waterfalls on wooden walkways in the Poconos. Closed in winter.
Dingmans|water|A 130-foot waterfall on a flat boardwalk.
Cucumber|water|A 30-foot waterfall just below the road, near Ohiopyle.
Hickory Run|odd|A flat field of nothing but boulders, left from the Ice Age.
Raystown|water|The largest lake that's all in Pennsylvania, with houseboats.
Kinzua|odd|A tornado knocked down half this railroad bridge. Walk out on what's left.
Hyner|drive|Look over the Susquehanna River from where the hang gliders jump.
Mount Washington|drive|Ride an old cable car up for the best view of Pittsburgh.
Allegheny|park|Half a million acres of woods, with overlooks and a big reservoir.
Delaware Water|park|The river cuts right through the mountain. Pull off and look, or hike up.
Independence|hist|The Liberty Bell, and the room where the Declaration was signed.
Valley Forge|hist|Log huts and rolling fields where Washington's army wintered in 1777.
Flight 93|hist|A quiet wall of names where the passengers fought back on 9/11.
Johnstown|hist|The broken dam that drowned a city in 1889.
Longwood|park|Giant glass gardenhouses and dancing fountains.
Strasburg|fun|A steam train ride past Amish farms.
Andy Warhol|museum|Seven floors of soup cans and silver balloons, in his home town.
"""
W["RI"] = """
Beavertail|beach|A lighthouse on the rocks, with crashing waves and good sunsets.
Lincoln Woods|park|A swimming pond and big boulders, minutes from Providence.
Colt|park|Open lawns and a bike path along Narragansett Bay.
Burlingame|park|A big campground beside a warm swimming pond.
Sachuest|park|Easy seaside trails, with deer, and snowy owls some winters.
Stepstone|water|Low stair-step waterfalls on a quiet woods walk.
Blackstone|park|A bike path beside an old canal and river.
Pawtuxet|town|A little old harbor village with a waterfall by the bridge.
Misquamicut|beach|A long sandy beach with an old-time amusement strip.
Narragansett|beach|Gentle surf and a seawall walk under old stone towers.
Mohegan|beach|Clay cliffs 150 feet high on Block Island, with stairs to the sand.
Point Judith|beach|A brown and white lighthouse by the Block Island ferry.
Brenton|park|Kites, sea breeze and a picnic lawn on Newport's Ocean Drive.
Watch Hill|beach|A tiny carousel from the 1870s, a lighthouse and a fancy beach town.
Touro|hist|The oldest synagogue building in the country, from 1763.
Roger Williams National|hist|A small park for the man who started Rhode Island on freedom of religion.
Slater|hist|The mill where America's factories began. Tours stop in winter.
Fort Adams|hist|A huge stone fort with tunnels, and the home of Newport's big music festivals.
RISD|museum|A fine art museum with a giant wooden Buddha.
Roger Williams Park|fun|One of the oldest zoos in the country, with red pandas and elephants.
Green Animals|odd|Giraffes, bears and an elephant, all trimmed out of bushes.
International Tennis|museum|Tennis history on grass courts you can play on yourself.
Newport Car|museum|Dozens of shiny cars you can walk right up to.
"""
W["VT"] = """
Green Mountain|park|Wooded mountains, ski towns and the Long Trail.
Mount Mansfield|park|Vermont's highest mountain. Take the toll road, the gondola or a trail.
Camel|park|A bare-topped mountain with a huge view, for strong hikers.
Smugglers|drive|A road so narrow it squeezes between boulders. Closed in winter.
Lake Willoughby|water|A deep blue lake between two cliffs.
Moss Glen|water|A tall waterfall in a deep notch, a short walk from the road.
Texas Falls|water|Green water twisting through smooth rock, beside the road.
Hamilton|water|A 125-foot waterfall sliding down bare rock.
Bingham|water|A 40-foot waterfall in a narrow gorge, near Stowe.
Warren Falls|water|A favorite swimming hole with rock ledges and clear pools.
Scenic Route|road|The classic Vermont drive, past farms, ski towns and cheese shops.
Mount Equinox|drive|A five-mile toll road to a mountaintop view.
Lake Champlain|water|Boats, bikes and sunsets over the Adirondacks, in Burlington.
Mount Philo|park|A short drive or walk to a big view over Lake Champlain.
Marsh-Billings|park|Old carriage roads through a forest, and a mansion full of paintings.
Hildene|hist|The summer home of Abraham Lincoln's son, with goats and a Pullman train car.
Bennington|hist|A 306-foot stone tower for a 1777 battle. An elevator goes up.
Ethan Allen|hist|The last home of the Green Mountain Boys' leader.
Calvin|hist|A whole village kept as it was the night Coolidge became president by lamplight.
Shelburne|museum|A steamboat, a lighthouse, a covered bridge and folk art, all in one big yard.
Billings|fun|A working dairy farm with Jersey cows and old-time rooms.
Vermont Teddy|fun|See the bears being stuffed, and make your own.
Fairbanks|museum|Stuffed birds and beasts in a lovely old hall, with a small planetarium.
"""
W["AZ"] = """
Saguaro|park|Forests of giant cactus with their arms up, on both sides of Tucson.
Petrified|park|Logs turned to sparkling stone, and the Painted Desert, on one drive.
Chiricahua|park|Thousands of balancing rock towers in a hidden corner of Arizona.
Kartchner|cave|A cave still growing, found by two friends and kept secret for years. Book the tour ahead.
Havasu|water|Blue-green water deep in the canyon. It's a ten-mile hike in, and you need a permit from the tribe.
Grand Falls|-|closed to visitors (Navajo Nation), seen on Google 12/13
Slide Rock|water|A natural water slide in red rock. Get there early in summer. The swim area closes at times, so check first.
Lake Powell|water|Blue water winding through red canyons, best from a boat.
Fossil|water|Bright blue pools and a waterfall. You need a permit in the warm months.
Horseshoe|park|Look down 1,000 feet at the river's perfect bend. It's a half-mile walk in full sun.
Monument Valley|park|The red towers from all the old Westerns. A 17-mile dirt loop goes around them.
Oak Creek|road|Curvy red rock road from Flagstaff down to Sedona, with swimming holes.
Sunset Crater|park|Walk over black lava at a volcano about 900 years old.
Montezuma Castle|hist|A five-story home built into a cliff about 800 years ago.
Tumac|hist|The walls of an old Spanish mission, and a nice river walk.
Mission San Xavier|hist|A bright white church in the desert, full of old paintings.
Tombstone|town|The real O.K. Corral town, with wooden sidewalks and daily gunfight shows.
Wupatki|hist|Red stone pueblos standing alone on the open desert.
Meteor|odd|A hole almost a mile wide, made by a rock from space.
Arizona-Sonora|fun|Part zoo, part garden, mostly outdoors. Go early when it's cool.
Musical|museum|Put on headphones and hear instruments from around 200 countries.
London Bridge|odd|The real London Bridge, moved stone by stone to the desert.
"""
W["CA"] = """
Joshua Tree|park|Twisted trees, giant piles of rock and a sky full of stars.
Death Valley|park|The lowest and hottest place in the country. Go in winter or spring.
Redwood|park|The tallest trees on earth, with elk in the meadows.
Sequoia|park|The biggest tree in the world, as tall as a 27-story building.
Burney|water|A 129-foot waterfall with springs pouring right out of the cliff.
McWay|water|A thin waterfall that drops onto a Big Sur beach. You see it from the path.
Yosemite Falls|water|One of the tallest waterfalls in North America. It can dry up by late summer.
Alamere|water|A waterfall that lands on the sand. It's 13 miles round trip, so plan for tides.
Lake Tahoe|water|A deep blue mountain lake. Emerald Bay is the famous view.
Glacier Point|drive|Look straight down on Yosemite Valley. The road closes in winter.
Point Reyes|beach|A windy lighthouse, elk and long wild beaches.
Zabriskie|park|Golden ripples of rock in Death Valley, a short walk up and best at sunrise.
Alcatraz|hist|The prison on the rock. Tickets sell out, so buy them early.
Hearst|hist|A newspaper king's palace on the hill, with gold-tiled pools.
Mission San Juan|hist|A ruined stone church and gardens where swallows come home in spring.
Manzanar|hist|A camp where more than 10,000 Japanese Americans were held in World War II.
Old Town San Diego|hist|California's first town, with old adobe houses and lots of Mexican food.
Monterey|fun|A kelp forest three stories tall, sea otters and jellies.
Griffith|museum|A free star museum with the best view of the Hollywood sign.
Disneyland|fun|The first Disney park, the one Walt walked in himself.
Winchester|odd|A mansion with stairs to nowhere and doors that open on walls.
Salvation|odd|A whole hill painted bright colors by one man in the desert.
"""
W["CO"] = """
Great Sand Dunes|park|The tallest sand dunes in the country. Rent a sled, and splash in the creek in late spring.
Black Canyon|park|Dark walls so deep and narrow that some spots get sun only minutes a day.
Colorado National|park|A 23-mile rim drive past red rock towers, near Grand Junction.
Bridal Veil|water|Colorado's tallest free-falling waterfall, at the end of Telluride's canyon.
Fish Creek|water|A 280-foot waterfall on a short walk near Steamboat.
Rifle Falls|water|Three waterfalls side by side, with little caves behind.
Seven Falls|water|A waterfall in seven steps in a narrow canyon, lit up some evenings. Closed for part of the winter.
Hanging Lake|water|A bright green lake on the side of a cliff. Steep hike, and you need a permit.
Trail Ridge|road|The highest paved through road in the country, over 12,000 feet. Open about late May to October.
Pikes Peak|road|Drive or take the train to a mountaintop at 14,115 feet. Eat a donut up there.
Maroon|park|Two striped peaks mirrored in a lake. You ride a shuttle in the busy season.
Million Dollar|road|A cliff-edge road with few guardrails, from Ouray to Silverton.
Independence|drive|A high, narrow pass near Aspen, at 12,095 feet. Closed in winter.
Bent|hist|A mud-brick trading post on the Santa Fe Trail, rebuilt with people in costume.
Molly Brown|hist|The home of the Titanic's most famous survivor.
Leadville|town|A silver boomtown two miles high, with bright old buildings.
Sand Creek|hist|A quiet place to remember the Cheyenne and Arapaho people killed here in 1864.
Durango|fun|A steam train along a cliff, through the mountains to Silverton.
Royal Gorge|drive|Walk a bridge almost 1,000 feet above the river, or ride over by gondola.
Red Rocks|fun|A concert stage between giant red rocks. By day you can walk the steps for free.
Meow Wolf|odd|Four floors of strange rooms made by hundreds of artists.
Glenwood Hot|fun|A hot spring pool longer than a football field, open all year.
"""
W["ID"] = """
City of Rocks|park|Granite towers where wagon trains camped and wrote their names in axle grease.
Bruneau|park|Climb North America's tallest single sand dune, then see the stars.
Sawtooth National Rec|park|Jagged peaks, hundreds of lakes and hot springs by the river.
Farragut|park|An old Navy training base on Idaho's deepest lake.
Mesa Falls|water|A 114-foot curtain of water with a boardwalk right at the edge.
Perrine Coulee|water|A 200-foot waterfall you can walk behind, at the edge of Twin Falls.
Fall Creek|water|Wide lacy falls spilling into the Snake River, near Swan Valley.
Redfish|water|A clear lake under the Sawtooth peaks, with a beach and a lodge.
Sawtooth Scenic|road|Mountain views all the way from Ketchum over Galena Summit to Stanley.
Hells Canyon|drive|A road along the bottom of the deepest river gorge in North America.
Perrine Memorial|drive|A bridge 486 feet over the Snake River, where people jump with parachutes all year.
Ponderosa|park|Tall pines and trails on a point in Payette Lake.
Old Idaho|hist|Cells, tattoos and escape stories, in a stone prison from 1872.
Minidoka|hist|Where more than 13,000 Japanese Americans were held in World War II. The visitor center is open part of the year.
Nez Perce|hist|The story of the Nimiipuu people, told where they lived.
Hagerman|museum|Home of a horse more than three million years old. See the bones at the visitor center.
Cataldo|hist|The oldest building in Idaho, put up without nails by the tribe and the priests.
Lava Hot|fun|Natural hot pools with no smell, plus a water park.
Silverwood|fun|Wooden coasters and a water park, in the woods of north Idaho. Open spring to fall.
Museum of Idaho|museum|Dinosaurs, pioneers and big traveling shows, in Idaho Falls.
Idaho Potato|odd|The world's largest potato chip, and a baked potato at the café.
Roaring Springs|fun|The biggest water park around, open in summer.
"""
W["MT"] = """
Yellowstone|park|The stone arch at Gardiner, and the only park gate open to cars all year.
Bighorn|park|Deep blue water between thousand-foot walls, with wild horses nearby.
Lewis and Clark|cave|A two-mile cave tour past tall, drippy formations, in the warm months.
Makoshika|park|Badlands where they dig up T. rex and triceratops bones.
Virginia Falls|water|A 50-foot waterfall, a little past St. Mary Falls on the same trail.
St. Mary Falls|water|Bright blue water in a rocky gorge, on an easy Glacier trail.
Kootenai|water|A wild river waterfall with a swinging bridge across it.
Ousel|water|A 100-foot waterfall on a short trail near Big Sky.
Going-to-the-Sun|road|Fifty miles of cliffs, snowfields and mountain goats. All open about July to October.
Beartooth|road|A road to nearly 11,000 feet, with snow in July. Closed in winter.
Seeley|water|A quiet lake with a canoe trail and giant larch trees.
Gates|park|A boat ride between tall cliffs, named by Meriwether Lewis.
Palisade|water|An 80-foot waterfall down dark columns of rock, on a paved path. The canyon road closes to cars from April to mid-May.
Grant-Kohrs|hist|A real cattle ranch from the open range days, still working.
Big Hole|hist|Where the Army attacked the Nez Perce camp at dawn in 1877.
Bannack|hist|More than 50 buildings of a real gold rush ghost town.
Virginia City|town|A gold rush town with its stores still full, and a little train.
Museum of the Rockies|museum|One of the best T. rex skeletons anywhere, and lots of triceratops.
World Museum|museum|Go 100 feet down an old Butte mine with a retired miner.
Bison Range|park|Drive a mountain loop past bison, elk and bears, on the tribes' land.
Grizzly|fun|See grizzlies and wolves up close that couldn't live in the wild.
Montana Vortex|odd|A tilted house where balls seem to roll uphill. Closed in winter.
"""
W["NM"] = """
Bisti|odd|Strange rock shapes that look like another planet. No trails, so mark your way.
Kasha|park|Cone-shaped rocks like stone tents. You need a ticket ahead of time. Closed on Tuesdays and Wednesdays and over the holidays.
Valles|park|A huge grassy bowl inside an old volcano, with herds of elk.
Sitting Bull|water|A 150-foot desert waterfall on a short paved path.
Jemez Falls|water|A 70-foot waterfall in the pines, on a short trail.
Nambe|water|A waterfall on Nambé Pueblo land. Closed in winter, and call first the rest of the year.
Fenton|water|A cool mountain trout lake under the pines.
Elephant Butte|water|New Mexico's biggest lake, for boats and sandy beaches.
Rio Grande Gorge|drive|Walk out on a bridge 600 feet over the river.
Sandia|fun|Ride a tram to over 10,000 feet. Sunset is the time to go.
Turquoise|road|The old road from Albuquerque to Santa Fe, through artsy mining towns.
Enchanted Circle|road|An 84-mile loop around the state's tallest mountain.
Organ|park|Sharp gray peaks right over Las Cruces, pink at sunset.
Bandelier|hist|Climb wooden ladders into rooms cut in the cliffs.
Chaco|hist|Great stone houses from a thousand years ago. The last miles are rough dirt.
Taos Pueblo|hist|Mud homes lived in for around a thousand years. People live here still, so ask before taking pictures.
Pecos|hist|A pueblo, a Spanish mission and a Civil War battlefield together.
Aztec Ruins|hist|A 400-room stone house, and a giant round room you can walk into.
Meow Wolf|odd|A house where the fridge is a door to another world.
International UFO|odd|All about the 1947 Roswell crash, with little green men.
Albuquerque|museum|The story of balloons, in the city with the biggest balloon show of all.
Georgia|museum|The flowers and bones of the painter who made New Mexico famous.
Very Large|odd|Twenty-seven giant radio dishes in the middle of nowhere, listening to space.
"""
W["NV"] = """
Great Basin|park|Trees thousands of years old, a marble cave and some of the darkest skies there are.
Red Rock|park|A 13-mile drive past red cliffs, just outside Las Vegas. Book a time in the busy months.
Cathedral|park|Tan clay spires with narrow slots you can walk into.
Berlin|odd|A ghost town next to the bones of giant sea reptiles.
Mary Jane|-|closed through 2026 (storm damage), seen on Google 12/13
Big Falls|-|Mount Charleston trail, closed by the Forest Service since 2024 with no reopening date
Hunter Creek|water|A 30-foot waterfall in the pines, on a six-mile round trip from Reno. The trailhead closes at times, so check first.
Lake Mead|water|Swim, boat or drive the shore of the lake behind Hoover Dam.
Sand Harbor|-|already on the map
Extraterrestrial|odd|An empty road near Area 51, with an alien-themed café at Rachel.
Lamoille|road|A 12-mile drive up a canyon carved by ice, with waterfalls and goats.
Mount Charleston|park|Pines and cool air, 30 degrees cooler than Las Vegas. There's snow in winter.
Black Rock|odd|A huge flat dry lake bed where land speed records were set. Go only when it's dry.
Hoover Dam|hist|Walk across one of the great dams, between two states.
Virginia City|town|A silver town on the hill, with wooden sidewalks, saloons and mine tours.
Nevada Northern|fun|Ride behind a real 1910 steam engine, in Ely.
Bowers|hist|A mansion built with silver money in 1863, with a spring-fed pool.
Fort Churchill|hist|Bare mud-brick walls of an 1860 Army fort.
Neon Museum|museum|Where old Las Vegas signs go to rest. The night tour lights them up.
National Automobile|museum|More than 200 cars, with real street scenes, in Reno.
Seven Magic|odd|Bright towers of stacked rocks in the desert, near Las Vegas.
International Car|odd|Old cars stuck nose-down in the desert and painted all over.
"""
W["OR"] = """
John Day|museum|Fossils of tiny horses and saber-toothed cats, in striped hills.
Oregon Dunes|beach|Forty miles of sand hills by the sea. Rent a dune buggy.
Smith Rock|park|Orange cliffs over a bending river, famous with climbers.
Oregon Caves|cave|A cave of real marble, on a chilly guided tour from spring to fall.
Silver Falls|water|Ten waterfalls on one loop, and you walk behind four of them.
Toketee|water|Two steps of water between dark stone columns. Check that the trail is open.
Watson|water|One of Oregon's tallest waterfalls, 272 feet, near Toketee.
Proxy|water|Lacy water spreading down a mossy wall, on a short loop.
Cannon Beach|-|already on the map
Cape Perpetua|beach|The highest viewpoint you can drive to on the Oregon coast, with Thor's Well below.
Historic Columbia|road|A 1916 road past waterfall after waterfall.
Samuel|beach|Twelve miles of sea arches and hidden beaches.
Painted Hills|park|Hills striped red, gold and black. Late afternoon is prettiest.
Fort Clatsop|hist|A copy of the little fort where Lewis and Clark spent a wet winter.
Fort Vancouver|hist|The home of the man they call the Father of Oregon, at the end of the trail.
Oregon Trail|hist|Wagon ruts you can stand in, and the story on the hill above them.
Pittock|hist|A 1914 mansion with the best view over Portland to Mount Hood.
Kam Wah|hist|A Chinese doctor's shop, left just as it was in the 1940s.
Oregon Coast Aquarium|fun|Walk through a tunnel with sharks, and watch the sea otters play.
Portland Japanese|park|Ponds, raked sand and quiet, in the hills over the city.
Tillamook|fun|Watch cheese being made, then eat the ice cream.
Evergreen|museum|The Spruce Goose, the giant wooden plane Howard Hughes flew only once. It used to be called Evergreen Aviation & Space Museum.
Oregon Vortex|odd|People seem to grow and shrink here. Open since 1930. Closed in winter.
"""
W["UT"] = """
Canyonlands|park|Canyons that go on forever. Mesa Arch at sunrise is the famous one.
Capitol Reef|park|Red cliffs and old pioneer orchards where you can pick fruit in season.
Bridal Veil|water|A 600-foot double waterfall you can see from the highway near Provo.
Lower Calf|water|A 126-foot waterfall into a cool green pool, six sandy miles round trip.
Kanarra|water|Wade up a narrow red canyon to a little waterfall. You need a permit.
Cascade Falls|water|Water shoots right out of a cliff, at the end of an easy trail.
Bear Lake|beach|A lake as blue as the Caribbean. Get a raspberry shake in town.
Dead Horse|park|A cliff 2,000 feet above a tight bend in the Colorado River.
Scenic Byway 12|road|Red rock, forest and a narrow ridge with drops on both sides.
Monument|park|The red towers from the old Westerns, on Navajo land at the Arizona line.
Goosenecks|drive|Park and look down on a river bent like a snake.
Cedar Breaks|park|An orange rock bowl at 10,000 feet. The road is closed in winter.
Golden Spike|hist|Where the railroad first joined East and West in 1869.
Temple Square|hist|The heart of Salt Lake City, with gardens and organ music. The temple has been closed for years of work, so check what's open.
Hovenweep|hist|Stone towers about 800 years old, on the edges of small canyons.
Fremont|hist|Rock art and a village found when they built the interstate.
Historic Cove|hist|A lava-rock fort from 1867, with free tours.
Dinosaur|museum|A wall with about 1,500 dinosaur bones still in the rock. You can touch some.
Goblin|odd|Thousands of little mushroom-shaped rocks to wander through.
Bonneville|odd|Flat white salt to the horizon, where cars go 600 miles an hour.
Natural History|museum|Dinosaurs, gems and Native stories, with a view over the city.
Homestead|odd|Swim in warm water inside a hollow rock dome. Book ahead.
"""
W["WA"] = """
North Cascades|park|Hundreds of glaciers and very few people.
Mount St|park|Look into the volcano that blew its side off in 1980. The main viewpoint, Johnston Ridge, is closed until 2027, so check.
Deception|beach|A high bridge over swirling water, with beaches and old forest.
Snoqualmie|water|A 268-foot waterfall by a famous lodge, half an hour from Seattle.
Palouse|water|A 200-foot waterfall in a dry rock bowl, far from anything.
Marymere|water|A 90-foot waterfall on an easy trail through giant trees.
Wallace|water|Nine waterfalls on one trail, with the mountains behind.
Whatcom|water|A stone bridge and a pretty waterfall, inside Bellingham.
Hurricane|drive|Drive up to wildflowers, deer and a wall of snowy peaks.
Artist|drive|The end of the road under Mount Baker. Usually open only mid-July to fall.
North Cascades Highway|road|Jagged peaks and green lakes. The high part closes in winter.
Diablo|drive|Pull over for a lake so green it looks painted.
Cape Flattery|beach|The far corner of the country, with sea caves and puffins. You need a Makah pass.
San Juan Island|hist|Where America and Britain nearly went to war over a pig.
Fort Vancouver|hist|A rebuilt fur trading fort, with bakers and blacksmiths at work.
Whitman|hist|A mission on the Oregon Trail, and why it ended in killing in 1847.
Klondike|museum|Where gold seekers packed for Alaska in 1897. Free, in old Seattle.
Fort Worden|hist|Dark old gun rooms to explore, a lighthouse and a beach.
Chihuly|museum|Glass flowers taller than you, right under the Space Needle.
Museum of Flight|museum|Walk through an Air Force One and a Concorde.
Leavenworth|town|A mountain town dressed like Bavaria, with a million lights in December.
Boeing|museum|All about how the big jets are built, near the factory. Check about tours first.
"""
W["WY"] = """
Fossil Butte|museum|Perfect fish in stone, from a lake 50 million years ago. Free.
Sinks|odd|A whole river drops into a cave and comes back up a quarter mile away.
Lower Falls|water|A 308-foot waterfall in a yellow canyon. Artist Point has the famous view.
Hidden Falls|water|A 100-foot waterfall across Jenny Lake. A boat can cut the walk short.
Shell Falls|water|A roaring waterfall in a granite canyon, on the way over the Bighorns.
Popo|water|A long waterfall in Sinks Canyon, three miles round trip.
Firehole|water|A 40-foot waterfall on a short one-way canyon drive.
Teton Park|road|The best seat for the Tetons, with lakes and elk along the way. Closed to cars in winter.
Beartooth|road|The high top of the drive, with alpine lakes and snow in July.
Chief Joseph|road|The way the Nez Perce ran from the Army, now a grand mountain drive.
Snowy Range|road|Clear lakes under white cliffs, at 10,800 feet. Closed in winter.
Flaming Gorge|water|Blue water in red canyons, with giant lake trout.
Fort Laramie|hist|The most important stop on the Oregon Trail, with old barracks to see.
Independence|hist|A big granite hump covered with names of the wagon train people.
Heart Mountain|hist|The story of 14,000 Japanese Americans held here in World War II.
South Pass|hist|A gold camp with its log stores and saloon still standing. Open in the warm months.
Register|hist|More pioneer names cut in soft stone, near deep wagon ruts.
Buffalo Bill|museum|Five museums in one: Buffalo Bill, guns, Plains tribes, art and nature.
Hot Springs|water|Colored rock terraces, and a free hot bath house.
Wyoming Dinosaur|museum|A 106-foot dinosaur, and a place to help dig.
National Museum|museum|Animal art on a hill over the elk refuge.
Cheyenne|museum|Carriages and rodeo stories from the Daddy of 'em All.
"""
W["AK"] = """
Glacier Bay|park|Ice crashing into the sea, and whales. You get there by boat or plane.
Katmai|park|Big brown bears catching salmon at Brooks Falls. You fly in, best in July.
Wrangell|park|The biggest national park of all, with an old copper mill town inside.
Nugget|water|A loud waterfall beside Mendenhall Glacier, on a flat one-mile trail.
Thunderbird|water|A 200-foot waterfall on an easy walk near Anchorage.
Horsetail|water|A 330-foot waterfall right beside the road in Keystone Canyon.
Portage|park|Ride a boat to the face of a glacier, an hour from Anchorage.
Seward Highway|road|Mountains on one side, sea on the other. Watch for white whales and sheep.
Hatcher|drive|A high, green mountain pass. The top is open about July to September.
Turnagain|drive|Huge tides that come in as a wave. Never walk on the mud.
Thompson|drive|One of the snowiest places in Alaska, with a glacier by the road.
Dalton|road|The long, lonely gravel road to the Arctic. Bring spare tires and gas.
Sitka|hist|Totem poles along a rainforest trail by the sea.
Klondike|hist|The gold rush town of Skagway, and the trail the miners climbed.
Alaska Native|museum|Village homes, dancers and stories from all of Alaska's peoples.
Russian Bishop|hist|A log house from 1842, when Alaska was Russian.
Independence Mine|hist|An old gold mine camp, high in the mountains.
Alaska SeaLife|fun|Puffins, sea lions and a hospital for sea animals.
Alaska Railroad|fun|Ride a glass-topped train past mountains, moose and glaciers.
Museum of the North|museum|A 36,000-year-old blue bison, and big Alaska art.
Chena|fun|Soak in a hot spring lake while the northern lights dance.
Alaska Wildlife|fun|See bears, moose and musk oxen that needed a safe home.
"""
W["HI"] = """
Haleakal|park|Sunrise above the clouds, on top of a volcano. Book the sunrise ahead.
Waimea Canyon|park|A red and green canyon called the Grand Canyon of the Pacific.
Na Pali|beach|Green cliffs straight up from the sea. See them by boat, or hike with a permit.
Koke|park|Cool forest trails and a lookout over the Nā Pali cliffs.
Akaka|water|A 442-foot waterfall on a short paved loop through the jungle.
Rainbow|water|An easy stop in Hilo. Sunny mornings make the rainbow.
Wailua|water|A double waterfall right beside the road.
Twin Falls|water|The first stop on the road to Hana, with a short walk and a fruit stand.
Waimea Falls|water|A paved garden walk to a waterfall where you can swim when the lifeguards say so.
Makapuu|beach|A paved trail to a lighthouse view. You may see whales in winter.
Diamond Head|park|Climb inside an old volcano for the view over Waikiki. Visitors need to book ahead.
Mauna Kea|park|Stars like you've never seen, at 9,200 feet. Bring a coat.
Puu Ualakaa|drive|The whole of Honolulu spread out below, and best at sunset.
Pearl Harbor|-|already on the map
Iolani|hist|The only royal palace in the country, where Hawaiʻi's last queen was held.
Puuhonua|hist|A place where people who broke the law could run to be safe.
Puukohola|hist|A giant stone temple built by King Kamehameha.
Kaloko|hist|Old fishponds and sea turtles on the sand, near Kona.
Polynesian|fun|Six island villages and a big evening show.
Bishop|museum|The best museum of Hawaiʻi and the Pacific, with a whale overhead.
Maui Ocean|fun|Walk through a tunnel with sharks and rays all around.
Hawaii Tropical|park|A boardwalk through a jungle valley, down to the sea.
Dole|fun|Pineapple soft serve, a little train and a giant maze.
"""
