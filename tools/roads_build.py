"""SAVE AS: roads_build.py   LOCATION: C:/MarvelApps/triphub/tools/roads_build.py
The big-highway map behind Trip Hub's "On my way" (Don't Miss It): towns and the highways that join them, so the phone can work out which way a
drive goes with no routing service, no cost, and nobody told where the traveler is headed. It is NOT turn-by-turn: straight lines between towns
on the highway, good to a few miles. Interstates first; a U.S. highway counts as slower (x 1.25).
Town spots come from Wikipedia, once, here on the PC (roads_towns.json keeps them). Writes ../places/roads.json = {"t": [[name, lat, lon]...], "r": [[a, b, kind]...]}
RUN:  python roads_build.py"""
import json, math, os, sys
from places_lookup_lib import HERE as H, api
I = """
I-5: San Diego CA, Los Angeles CA, Santa Clarita CA, Coalinga CA, Stockton CA, Sacramento CA, Redding CA, Medford OR, Roseburg OR, Eugene OR, Salem OR, Portland OR, Olympia WA, Tacoma WA, Seattle WA, Bellingham WA
I-8: San Diego CA, El Centro CA, Yuma AZ, Gila Bend AZ, Casa Grande AZ
I-10: Los Angeles CA, San Bernardino CA, Palm Springs CA, Blythe CA, Phoenix AZ, Casa Grande AZ, Tucson AZ, Benson AZ, Willcox AZ, Lordsburg NM, Deming NM, Las Cruces NM, El Paso TX, Van Horn TX, Fort Stockton TX, Ozona TX, Kerrville TX, San Antonio TX, Houston TX, Beaumont TX, Lake Charles LA, Lafayette LA, Baton Rouge LA, New Orleans LA, Slidell LA, Gulfport MS, Mobile AL, Pensacola FL, Crestview FL, Marianna FL, Tallahassee FL, Lake City FL, Jacksonville FL
I-12: Baton Rouge LA, Hammond LA, Slidell LA
I-15: San Diego CA, San Bernardino CA, Barstow CA, Las Vegas NV, St. George UT, Cedar City UT, Beaver UT, Provo UT, Salt Lake City UT, Ogden UT, Pocatello ID, Idaho Falls ID, Dillon MT, Butte MT, Helena MT, Great Falls MT, Shelby MT
I-17: Phoenix AZ, Camp Verde AZ, Flagstaff AZ
I-20: Van Horn TX, Odessa TX, Abilene TX, Fort Worth TX, Dallas TX, Tyler TX, Shreveport LA, Ruston LA, Monroe LA, Vicksburg MS, Jackson MS, Meridian MS, Tuscaloosa AL, Birmingham AL, Anniston AL, Atlanta GA, Augusta GA, Columbia SC, Florence SC
I-22: Memphis TN, Tupelo MS, Jasper AL, Birmingham AL
I-24: Metropolis IL, Paducah KY, Clarksville TN, Nashville TN, Murfreesboro TN, Chattanooga TN
I-25: Las Cruces NM, Truth or Consequences NM, Socorro NM, Albuquerque NM, Santa Fe NM, Las Vegas NM, Raton NM, Pueblo CO, Colorado Springs CO, Denver CO, Fort Collins CO, Cheyenne WY, Casper WY, Buffalo WY
I-26: Charleston SC, Columbia SC, Spartanburg SC, Asheville NC, Johnson City TN, Kingsport TN
I-27: Lubbock TX, Amarillo TX
I-29: Kansas City MO, St. Joseph MO, Omaha NE, Sioux City IA, Sioux Falls SD, Watertown SD, Fargo ND, Grand Forks ND
I-30: Dallas TX, Sulphur Springs TX, Texarkana AR, Arkadelphia AR, Little Rock AR
I-35: Laredo TX, San Antonio TX, Austin TX, Waco TX, Fort Worth TX, Gainesville TX, Ardmore OK, Oklahoma City OK, Blackwell OK, Wichita KS, Emporia KS, Kansas City MO, Des Moines IA, Mason City IA, Albert Lea MN, Minneapolis MN, Duluth MN
I-35E: Waco TX, Dallas TX, Gainesville TX
I-37: San Antonio TX, Corpus Christi TX
I-39: Bloomington IL, Rockford IL, Madison WI, Wausau WI
I-40: Barstow CA, Needles CA, Kingman AZ, Flagstaff AZ, Holbrook AZ, Gallup NM, Albuquerque NM, Santa Rosa NM, Tucumcari NM, Amarillo TX, Shamrock TX, Clinton OK, Oklahoma City OK, Henryetta OK, Fort Smith AR, Russellville AR, Conway AR, Little Rock AR, Forrest City AR, Memphis TN, Jackson TN, Nashville TN, Cookeville TN, Knoxville TN, Asheville NC, Statesville NC, Winston-Salem NC, Greensboro NC, Durham NC, Raleigh NC, Benson NC, Wilmington NC
I-43: Milwaukee WI, Green Bay WI
I-44: Wichita Falls TX, Lawton OK, Oklahoma City OK, Tulsa OK, Joplin MO, Springfield MO, Rolla MO, St. Louis MO
I-49: Lafayette LA, Alexandria LA, Natchitoches LA, Shreveport LA, Texarkana AR
I-49N: Fort Smith AR, Fayetteville AR, Bentonville AR, Joplin MO, Nevada MO, Kansas City MO
I-55: New Orleans LA, Hammond LA, Jackson MS, Grenada MS, Memphis TN, Blytheville AR, Sikeston MO, Cape Girardeau MO, St. Louis MO, Springfield IL, Bloomington IL, Joliet IL, Chicago IL
I-57: Sikeston MO, Cairo IL, Marion IL, Mount Vernon IL, Effingham IL, Champaign IL, Chicago IL
I-59: Slidell LA, Hattiesburg MS, Meridian MS
I-59N: Birmingham AL, Gadsden AL, Chattanooga TN
I-64: St. Louis MO, Mount Vernon IL, Evansville IN, Louisville KY, Lexington KY, Ashland KY, Charleston WV, Beckley WV, Lewisburg WV, Lexington VA, Staunton VA, Charlottesville VA, Richmond VA, Williamsburg VA, Norfolk VA
I-65: Mobile AL, Montgomery AL, Birmingham AL, Huntsville AL, Nashville TN, Bowling Green KY, Elizabethtown KY, Louisville KY, Columbus IN, Indianapolis IN, Lafayette IN, Gary IN
I-66: Washington DC, Front Royal VA
I-68: Morgantown WV, Cumberland MD, Hancock MD
I-69: Indianapolis IN, Fort Wayne IN, Lansing MI, Flint MI
I-70: Cove Fort UT, Green River UT, Grand Junction CO, Glenwood Springs CO, Denver CO, Limon CO, Goodland KS, Hays KS, Salina KS, Topeka KS, Kansas City MO, Columbia MO, St. Louis MO, Effingham IL, Terre Haute IN, Indianapolis IN, Richmond IN, Dayton OH, Columbus OH, Wheeling WV, Washington PA, Breezewood PA, Hancock MD, Hagerstown MD, Frederick MD, Baltimore MD
I-71: Louisville KY, Cincinnati OH, Columbus OH, Mansfield OH, Cleveland OH
I-74: Davenport IA, Galesburg IL, Peoria IL, Bloomington IL, Champaign IL, Indianapolis IN, Cincinnati OH
I-75: Naples FL, Fort Myers FL, Sarasota FL, Tampa FL, Ocala FL, Gainesville FL, Lake City FL, Valdosta GA, Tifton GA, Macon GA, Atlanta GA, Dalton GA, Chattanooga TN, Knoxville TN, Corbin KY, Lexington KY, Cincinnati OH, Dayton OH, Lima OH, Toledo OH, Detroit MI, Flint MI, Bay City MI, Grayling MI, Mackinaw City MI, Sault Ste. Marie MI
I-75A: Naples FL, Fort Lauderdale FL
I-76: Denver CO, Sterling CO, Julesburg CO
I-76E: Akron OH, Youngstown OH, Pittsburgh PA, Breezewood PA, Harrisburg PA, Philadelphia PA
I-77: Columbia SC, Charlotte NC, Statesville NC, Wytheville VA, Beckley WV, Charleston WV, Parkersburg WV, Canton OH, Akron OH, Cleveland OH
I-78: Harrisburg PA, Allentown PA, New York City NY
I-79: Charleston WV, Clarksburg WV, Morgantown WV, Washington PA, Pittsburgh PA, Erie PA
I-80: San Francisco CA, Sacramento CA, Truckee CA, Reno NV, Winnemucca NV, Elko NV, Wendover UT, Salt Lake City UT, Evanston WY, Rock Springs WY, Rawlins WY, Laramie WY, Cheyenne WY, Sidney NE, Julesburg CO, North Platte NE, Kearney NE, Grand Island NE, Lincoln NE, Omaha NE, Des Moines IA, Iowa City IA, Davenport IA, Joliet IL, Gary IN, South Bend IN, Toledo OH, Cleveland OH, Youngstown OH, Clearfield PA, Bloomsburg PA, Stroudsburg PA, New York City NY
I-81: Knoxville TN, Kingsport TN, Bristol VA, Wytheville VA, Roanoke VA, Lexington VA, Staunton VA, Harrisonburg VA, Front Royal VA, Winchester VA, Hagerstown MD, Harrisburg PA, Wilkes-Barre PA, Scranton PA, Binghamton NY, Syracuse NY, Watertown NY
I-82: Ellensburg WA, Yakima WA, Kennewick WA, Hermiston OR
I-84: Portland OR, The Dalles OR, Hermiston OR, Pendleton OR, Baker City OR, Boise ID, Twin Falls ID, Burley ID, Ogden UT
I-84E: Scranton PA, Newburgh NY, Danbury CT, Hartford CT, Sturbridge MA
I-85: Montgomery AL, Auburn AL, Atlanta GA, Greenville SC, Spartanburg SC, Charlotte NC, Greensboro NC, Durham NC, South Hill VA, Petersburg VA
I-86: Erie PA, Jamestown NY, Corning NY, Binghamton NY
I-86W: Burley ID, Pocatello ID
I-87: New York City NY, Newburgh NY, Albany NY, Lake George NY, Plattsburgh NY
I-89: Concord NH, White River Junction VT, Montpelier VT, Burlington VT
I-90: Seattle WA, Ellensburg WA, Moses Lake WA, Spokane WA, Coeur d'Alene ID, Missoula MT, Butte MT, Bozeman MT, Billings MT, Crow Agency MT, Sheridan WY, Buffalo WY, Gillette WY, Rapid City SD, Wall SD, Murdo SD, Mitchell SD, Sioux Falls SD, Albert Lea MN, La Crosse WI, Tomah WI, Wisconsin Dells WI, Madison WI, Rockford IL, Chicago IL, Gary IN
I-90E: Cleveland OH, Erie PA, Buffalo NY, Rochester NY, Syracuse NY, Utica NY, Albany NY, Springfield MA, Sturbridge MA, Worcester MA, Boston MA
I-91: New Haven CT, Hartford CT, Springfield MA, Brattleboro VT, White River Junction VT, St. Johnsbury VT
I-93: Boston MA, Manchester NH, Concord NH, Lincoln NH, St. Johnsbury VT
I-94: Billings MT, Miles City MT, Glendive MT, Medora ND, Dickinson ND, Bismarck ND, Jamestown ND, Fargo ND, St. Cloud MN, Minneapolis MN, Eau Claire WI, Tomah WI
I-94E: Madison WI, Milwaukee WI, Chicago IL
I-94M: Gary IN, Benton Harbor MI, Kalamazoo MI, Jackson MI, Ann Arbor MI, Detroit MI
I-95: Miami FL, Fort Lauderdale FL, West Palm Beach FL, Melbourne FL, Daytona Beach FL, St. Augustine FL, Jacksonville FL, Brunswick GA, Savannah GA, Walterboro SC, Florence SC, Lumberton NC, Benson NC, Rocky Mount NC, Petersburg VA, Richmond VA, Fredericksburg VA, Washington DC, Baltimore MD, Wilmington DE, Philadelphia PA, Trenton NJ, New York City NY, New Haven CT, Providence RI, Boston MA, Portsmouth NH, Portland ME, Augusta ME, Bangor ME, Houlton ME
I-95C: Walterboro SC, Charleston SC
I-96: Detroit MI, Lansing MI, Grand Rapids MI, Muskegon MI
I-4: Tampa FL, Orlando FL, Daytona Beach FL
I-16: Macon GA, Savannah GA
I-135: Wichita KS, Salina KS
FL-TPK: Orlando FL, West Palm Beach FL
I-72: Springfield IL, Hannibal MO
I-195: Philadelphia PA, Atlantic City NJ
"""
U = """
US-1: Miami FL, Key Largo FL, Marathon FL, Key West FL
US-1ME: Augusta ME, Rockland ME, Ellsworth ME
US-1B: Bangor ME, Ellsworth ME, Bar Harbor ME
US-2: Spokane WA, Sandpoint ID, Kalispell MT, West Glacier MT, Shelby MT, Havre MT, Glasgow MT, Williston ND, Minot ND, Rugby ND, Grand Forks ND, Bemidji MN, Duluth MN, Ashland WI, Ironwood MI, Iron Mountain MI, Escanaba MI, St. Ignace MI, Mackinaw City MI
US-2E: Burlington VT, Montpelier VT, St. Johnsbury VT, Gorham NH, Bangor ME
US-6: Boston MA, Plymouth MA, Hyannis MA, Provincetown MA
US-12: Missoula MT, Lewiston ID, Kennewick WA
US-12B: Yakima WA, Packwood WA, Olympia WA
US-13: Wilmington DE, Dover DE, Salisbury MD, Norfolk VA
US-50M: Salisbury MD, Ocean City MD
US-50B: Washington DC, Annapolis MD, Easton MD, Salisbury MD
DE-1: Dover DE, Rehoboth Beach DE, Ocean City MD
US-14: Cody WY, Sheridan WY
US-16: Buffalo WY, Worland WY, Cody WY, Yellowstone National Park WY, West Yellowstone MT, Bozeman MT
US-17: Wilmington NC, Myrtle Beach SC, Charleston SC, Savannah GA
US-19: Asheville NC, Cherokee NC, Gatlinburg TN, Knoxville TN
US-19F: Tampa FL, Weeki Wachee FL, Perry FL, Tallahassee FL
US-20: Albany OR, Bend OR, Burns OR, Ontario OR, Boise ID
US-20I: Twin Falls ID, Arco ID, Idaho Falls ID, West Yellowstone MT
US-20N: Casper WY, Chadron NE, Valentine NE, O'Neill NE, Sioux City IA
US-385: Rapid City SD, Hot Springs SD, Chadron NE, Alliance NE, Sidney NE
US-26: Alliance NE, Scottsbluff NE, Cheyenne WY
US-191: Rock Springs WY, Jackson WY, Yellowstone National Park WY
US-89: Flagstaff AZ, Page AZ, Kanab UT, Bryce UT, Beaver UT
US-89G: Flagstaff AZ, Grand Canyon Village AZ
AZ-64: Grand Canyon Village AZ, Williams AZ, Kingman AZ
UT-9: St. George UT, Springdale UT, Kanab UT
US-89J: Jackson WY, Afton WY, Logan UT, Ogden UT
US-191U: Green River UT, Moab UT, Monticello UT, Cortez CO
US-160: Cortez CO, Durango CO, Pagosa Springs CO, Alamosa CO, Walsenburg CO, Pueblo CO
US-160A: Page AZ, Kayenta AZ, Cortez CO
US-163: Kayenta AZ, Monticello UT
US-491: Gallup NM, Farmington NM, Durango CO
US-550: Farmington NM, Albuquerque NM
US-285: Santa Fe NM, Alamosa CO, Salida CO, Denver CO
US-285S: Santa Rosa NM, Roswell NM, Carlsbad NM, Pecos TX, Fort Stockton TX
US-62: El Paso TX, Carlsbad NM, Hobbs NM, Lubbock TX
US-70N: Las Cruces NM, Alamogordo NM, Roswell NM, Clovis NM, Amarillo TX
US-54: El Paso TX, Alamogordo NM, Tucumcari NM, Dalhart TX, Guymon OK, Liberal KS, Pratt KS, Wichita KS
US-87: Raton NM, Dalhart TX, Amarillo TX
US-287: Amarillo TX, Childress TX, Wichita Falls TX, Fort Worth TX
US-84: Lubbock TX, Abilene TX
US-385T: Fort Stockton TX, Marathon TX, Terlingua TX, Marfa TX, Van Horn TX
US-90: Marathon TX, Del Rio TX, San Antonio TX
US-281: San Antonio TX, Fredericksburg TX, Abilene TX
US-77: Houston TX, Victoria TX, Corpus Christi TX, Brownsville TX
I-45: Dallas TX, Huntsville TX, Houston TX, Galveston TX
US-59: Houston TX, Lufkin TX, Texarkana AR
US-69: Beaumont TX, Lufkin TX, Tyler TX
US-69O: Dallas TX, Durant OK, McAlester OK, Henryetta OK, Muskogee OK, Vinita OK
US-75: Henryetta OK, Tulsa OK, Coffeyville KS, Emporia KS
US-412: Tulsa OK, Siloam Springs AR, Fayetteville AR
US-259: Fort Smith AR, Talihina OK, Broken Bow OK, Texarkana AR
US-270: Hot Springs AR, Mount Ida AR, Mena AR, McAlester OK
US-70A: Little Rock AR, Hot Springs AR, De Queen AR, Broken Bow OK, Durant OK, Ardmore OK
US-71: Fort Smith AR, Mena AR, De Queen AR, Texarkana AR
US-65: Conway AR, Harrison AR, Branson MO, Springfield MO
US-65S: Little Rock AR, Pine Bluff AR, Lake Village AR, Greenville MS
US-65L: Lake Village AR, Tallulah LA
US-82: Texarkana AR, Magnolia AR, El Dorado AR, Lake Village AR
US-82M: Greenville MS, Indianola MS, Greenwood MS, Grenada MS, Columbus MS, Tuscaloosa AL
US-61: Memphis TN, Clarksdale MS, Cleveland MS, Greenville MS, Vicksburg MS, Natchez MS, Baton Rouge LA
US-167: Little Rock AR, El Dorado AR, Ruston LA, Alexandria LA
US-67: Little Rock AR, Searcy AR, Newport AR, Walnut Ridge AR, Poplar Bluff MO, Sikeston MO
US-63: Walnut Ridge AR, Jonesboro AR, Memphis TN
US-63M: Walnut Ridge AR, Mammoth Spring AR, West Plains MO, Rolla MO, Columbia MO
US-60: Springfield MO, West Plains MO, Van Buren MO, Poplar Bluff MO
US-62A: Fayetteville AR, Eureka Springs AR, Harrison AR, Mountain Home AR, Walnut Ridge AR
US-54M: Nevada MO, Camdenton MO, Jefferson City MO, Columbia MO
US-54N: Springfield MO, Camdenton MO
US-61M: St. Louis MO, Hannibal MO, Burlington IA, Davenport IA, Dubuque IA, La Crosse WI
US-151: Dubuque IA, Madison WI
US-20E: Rockford IL, Dubuque IA, Waterloo IA, Sioux City IA
US-218: Iowa City IA, Waterloo IA, Mason City IA
US-49: Jackson MS, Hattiesburg MS, Gulfport MS
US-98: Hattiesburg MS, Mobile AL
US-49D: Jackson MS, Yazoo City MS, Greenwood MS, Clarksdale MS
US-84M: Natchez MS, Brookhaven MS, Hattiesburg MS
US-98F: Pensacola FL, Destin FL, Panama City FL, Apalachicola FL, Perry FL
US-331: Crestview FL, Destin FL
US-331A: Montgomery AL, Andalusia AL, Crestview FL
US-31: Mobile AL, Gulf Shores AL, Pensacola FL
US-231: Montgomery AL, Dothan AL, Marianna FL, Panama City FL
US-231T: Tallahassee FL, Dothan AL
US-280: Birmingham AL, Auburn AL, Columbus GA, Albany GA, Tifton GA
I-185: Columbus GA, Atlanta GA
US-80: Meridian MS, Selma AL, Montgomery AL
US-45: Meridian MS, Columbus MS, Tupelo MS, Corinth MS, Jackson TN
US-45N: Jackson TN, Union City TN, Paducah KY
US-51: Memphis TN, Dyersburg TN, Union City TN, Cairo IL
NTP: Tupelo MS, Florence AL, Nashville TN
NTP-S: Natchez MS, Jackson MS, Kosciusko MS, Tupelo MS
US-72: Memphis TN, Corinth MS, Florence AL, Huntsville AL, Chattanooga TN
US-129: Macon GA, Athens GA, Helen GA, Cherokee NC
US-441: Atlanta GA, Helen GA
US-23: Atlanta GA, Franklin NC, Asheville NC
US-74: Charlotte NC, Asheville NC
US-74E: Charlotte NC, Lumberton NC, Wilmington NC
US-64: Raleigh NC, Rocky Mount NC, Williamston NC, Nags Head NC, Buxton NC
US-158: Norfolk VA, Nags Head NC
BRP: Asheville NC, Linville NC, Boone NC, Roanoke VA
US-421: Boone NC, Winston-Salem NC
US-52: Florence SC, Charleston SC
US-501: Florence SC, Myrtle Beach SC
US-29: Charlottesville VA, Lynchburg VA, Greensboro NC
US-29N: Charlottesville VA, Washington DC
US-460: Roanoke VA, Lynchburg VA, Petersburg VA
US-19W: Beckley WV, Fayetteville WV, Clarksburg WV
US-33: Harrisonburg VA, Elkins WV, Clarksburg WV
US-50O: Clarksburg WV, Parkersburg WV, Athens OH, Cincinnati OH
US-33O: Athens OH, Logan OH, Columbus OH
US-23K: Ashland KY, Portsmouth OH, Columbus OH
US-23K2: Kingsport TN, Pikeville KY, Ashland KY
BG: Elizabethtown KY, Bardstown KY, Lexington KY
WKP: Paducah KY, Elizabethtown KY
US-41: Evansville IN, Clarksville TN
US-150: Evansville IN, French Lick IN, Louisville KY
US-41N: Evansville IN, Terre Haute IN, Gary IN
US-6O: Toledo OH, Sandusky OH, Cleveland OH
US-31M: South Bend IN, Benton Harbor MI, Muskegon MI, Ludington MI, Traverse City MI, Petoskey MI, Mackinaw City MI
US-131: Kalamazoo MI, Grand Rapids MI, Cadillac MI, Petoskey MI
M-28: Escanaba MI, Munising MI, Sault Ste. Marie MI
M-28W: Munising MI, Marquette MI, Ironwood MI
US-41G: Green Bay WI, Escanaba MI
WI-42: Green Bay WI, Sturgeon Bay WI, Baileys Harbor WI
US-53: Eau Claire WI, Duluth MN, International Falls MN
MN-61: Duluth MN, Two Harbors MN, Grand Marais MN
US-71N: Bemidji MN, International Falls MN
US-83: Murdo SD, Pierre SD, Bismarck ND, Minot ND
US-83N: North Platte NE, Valentine NE, Murdo SD
US-83K: North Platte NE, McCook NE, Oakley KS, Garden City KS, Liberal KS
US-50K: Pueblo CO, La Junta CO, Garden City KS, Dodge City KS, Hutchinson KS, Emporia KS
US-50W: Pueblo CO, Salida CO, Gunnison CO, Montrose CO, Grand Junction CO
US-34: Denver CO, Estes Park CO, Fort Collins CO
US-36K: Wichita KS, Hutchinson KS, Salina KS
US-85: Dickinson ND, Belle Fourche SD, Rapid City SD
US-212: Belle Fourche SD, Crow Agency MT
US-24W: Gillette WY, Devils Tower WY, Belle Fourche SD
US-93: Missoula MT, Polson MT, Kalispell MT
US-93I: Missoula MT, Salmon ID, Arco ID
US-93N: Twin Falls ID, Elko NV
US-95: Las Vegas NV, Beatty NV, Tonopah NV, Fallon NV, Reno NV
US-93K: Las Vegas NV, Kingman AZ, Phoenix AZ
US-93E: Las Vegas NV, Ely NV, Wells NV
US-50N: Fallon NV, Austin NV, Ely NV, Delta UT, Provo UT
US-95B: Winnemucca NV, Burns OR
US-95C: Boise ID, Lewiston ID, Coeur d'Alene ID
US-395: Los Angeles CA, Mojave CA, Bishop CA, Lee Vining CA, Reno NV
CA-99: Santa Clarita CA, Bakersfield CA, Fresno CA, Stockton CA
CA-41: Fresno CA, Yosemite Valley CA, Lee Vining CA
CA-58: Barstow CA, Mojave CA, Bakersfield CA
CA-140: Yosemite Valley CA, Stockton CA
US-101: Los Angeles CA, Santa Barbara CA, San Luis Obispo CA, Salinas CA, San Jose CA, San Francisco CA, Santa Rosa CA, Ukiah CA, Eureka CA, Crescent City CA, Brookings OR, Coos Bay OR, Newport OR, Cannon Beach OR, Astoria OR, Aberdeen WA, Forks WA, Port Angeles WA, Olympia WA
CA-1: San Luis Obispo CA, Big Sur CA, Monterey CA, Salinas CA
US-50L: Sacramento CA, South Lake Tahoe CA, Reno NV
US-199: Crescent City CA, Medford OR
US-97: Medford OR, Crater Lake OR, Bend OR, The Dalles OR
US-20P: Newport OR, Albany OR
US-26P: Cannon Beach OR, Portland OR
I-5A: Salem OR, Albany OR, Eugene OR
US-2W: Seattle WA, Wenatchee WA, Spokane WA
US-89M: Bozeman MT, Livingston MT, Yellowstone National Park WY
US-89N: Great Falls MT, St. Mary MT, West Glacier MT
US-60A: Phoenix AZ, Globe AZ, Show Low AZ, Holbrook AZ
AZ-87: Phoenix AZ, Payson AZ, Holbrook AZ
AZ-179: Camp Verde AZ, Sedona AZ, Flagstaff AZ
US-70G: Globe AZ, Lordsburg NM
US-60N: Show Low AZ, Socorro NM
US-9: Albany NY, Bennington VT, Brattleboro VT
US-7: Danbury CT, Pittsfield MA, Bennington VT, Rutland VT, Burlington VT
US-4: Lake George NY, Rutland VT, White River Junction VT
VT-100: Montpelier VT, Stowe VT, Burlington VT
NY-73: Lake George NY, Lake Placid NY, Plattsburgh NY
NY-3: Watertown NY, Lake Placid NY
NY-28: Utica NY, Lake Placid NY
US-219: Buffalo NY, Bradford PA, Clearfield PA, Altoona PA, Breezewood PA
US-22: Pittsburgh PA, Altoona PA, Harrisburg PA
US-15: Frederick MD, Gettysburg PA, Harrisburg PA, Williamsport PA, Corning NY
US-30: Breezewood PA, Gettysburg PA, Lancaster PA, Philadelphia PA
US-30N: Philadelphia PA, Lancaster PA
I-476: Philadelphia PA, Allentown PA, Scranton PA
I-390: Rochester NY, Corning NY
GSP: New York City NY, Toms River NJ, Atlantic City NJ, Cape May NJ
I-195R: Providence RI, Plymouth MA
RI-1: Providence RI, Newport RI
US-1R: New Haven CT, Mystic CT, Providence RI
US-302: Portland ME, North Conway NH, Gorham NH
NH-16: Portsmouth NH, North Conway NH
NH-112: Lincoln NH, North Conway NH
NH-3: Lincoln NH, Bretton Woods NH, Gorham NH
I-295: Portland ME, Brunswick ME, Rockland ME
I-97: Baltimore MD, Annapolis MD
US-27: Miami FL, Clewiston FL, Lake Wales FL, Orlando FL
US-27N: Ocala FL, Orlando FL
US-41T: Miami FL, Naples FL
US-19K: Gainesville FL, Perry FL
FL-100: Gainesville FL, Palatka FL, St. Augustine FL
AK-1: Homer AK, Soldotna AK, Anchorage AK, Palmer AK, Glennallen AK, Tok AK, Fairbanks AK
AK-3: Anchorage AK, Talkeetna AK, Denali Park AK, Fairbanks AK
AK-9: Seward AK, Soldotna AK
AK-9B: Seward AK, Anchorage AK
AK-4: Glennallen AK, Valdez AK
"""
ST = dict(x.split(":") for x in "AL:Alabama AK:Alaska AZ:Arizona AR:Arkansas CA:California CO:Colorado CT:Connecticut DE:Delaware FL:Florida GA:Georgia ID:Idaho IL:Illinois IN:Indiana IA:Iowa KS:Kansas KY:Kentucky LA:Louisiana ME:Maine MD:Maryland MA:Massachusetts MI:Michigan MN:Minnesota MS:Mississippi MO:Missouri MT:Montana NE:Nebraska NV:Nevada NH:New_Hampshire NJ:New_Jersey NM:New_Mexico NY:New_York NC:North_Carolina ND:North_Dakota OH:Ohio OK:Oklahoma OR:Oregon PA:Pennsylvania RI:Rhode_Island SC:South_Carolina SD:South_Dakota TN:Tennessee TX:Texas UT:Utah VT:Vermont VA:Virginia WA:Washington WV:West_Virginia WI:Wisconsin WY:Wyoming".split())
PAGE = {"New York City NY": "New York City", "Washington DC": "Washington, D.C.", "Texarkana AR": "Texarkana, Arkansas", "Yellowstone National Park WY": "West Thumb Geyser Basin", "Yosemite Valley CA": "Yosemite Valley", "Cove Fort UT": "Cove Fort", "Bretton Woods NH": "Bretton Woods, New Hampshire", "Crater Lake OR": "Crater Lake", "Denali Park AK": "Denali Park, Alaska", "Big Sur CA": "Big Sur"}
FIX = {"Yellowstone National Park WY": [44.46, -110.83], "Big Sur CA": [36.27, -121.81], "Bryce UT": [37.67, -112.16], "Lincoln NH": [44.04, -71.67], "Linville NC": [36.07, -81.87], "Des Moines IA": [41.587, -93.625], "Lake George NY": [43.426, -73.712], "Minot ND": [48.233, -101.296], "Columbus MS": [33.496, -88.427], "Helen GA": [34.701, -83.729], "Lynchburg VA": [37.414, -79.142], "Rutland VT": [43.608, -72.972]}
roads = [(k, [c.strip() for c in v.split(",")]) for k, txt in ((0, I), (1, U)) for l in txt.strip().splitlines() for v in [l.split(": ", 1)[1]]]
roads = [(0 if l.startswith("I-45") else k, c) for (k, c), l in zip(roads, I.strip().splitlines() + U.strip().splitlines())]
names = []
for _, c in roads:
    for n in c:
        if n not in names: names.append(n)
title = lambda n: PAGE.get(n) or f"{n[:-3]}, {ST[n[-2:]].replace('_', ' ')}"
TF = os.path.join(H, "roads_towns.json"); towns = json.load(open(TF, encoding="utf-8")) if os.path.exists(TF) else {}
todo = [n for n in names if n not in towns and n not in FIX]
for i in range(0, len(todo), 50):
    part = todo[i:i + 50]; r = api("en.wikipedia.org", action="query", redirects=1, titles="|".join(title(n) for n in part), prop="coordinates", colimit=50)["query"]
    to = {x["from"]: x["to"] for k in ("normalized", "redirects") for x in r.get(k, [])}; pages = {p["title"]: p for p in r["pages"].values()}
    for n in part:
        t = title(n)
        for _ in range(3): t = to.get(t, t)
        c = (pages.get(t, {}).get("coordinates") or [None])[0]
        if c: towns[n] = [round(c["lat"], 3), round(c["lon"], 3)]
    json.dump(towns, open(TF, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
towns.update(FIX); miss = [n for n in names if n not in towns]
print(len(names), "towns; no spot for:", miss)
def mi(a, b):
    r = math.pi / 180; x = math.sin((b[0] - a[0]) * r / 2) ** 2 + math.cos(a[0] * r) * math.cos(b[0] * r) * math.sin((b[1] - a[1]) * r / 2) ** 2; return 7918 * math.asin(math.sqrt(x))
E = {}
for k, c in roads:
    for a, b in zip(c, c[1:]):
        if a in towns and b in towns:
            q = tuple(sorted((a, b))); E[q] = min(k, E.get(q, 9))
for (a, b), k in E.items():
    if mi(towns[a], towns[b]) > 175: print("  long hop, look at it:", a, "-", b, round(mi(towns[a], towns[b])))
import heapq
G = {}
for (a, b), k in E.items(): d = mi(towns[a], towns[b]); G.setdefault(a, []).append((b, d, k)); G.setdefault(b, []).append((a, d, k))
def way(a, b):
    Q, seen = [(0, 0, a, [a])], set()
    while Q:
        c, d, n, p = heapq.heappop(Q)
        if n == b: return round(d), p
        if n in seen: continue
        seen.add(n)
        for m, l, k in G[n]:
            if m not in seen: heapq.heappush(Q, (c + l * (1.25 if k else 1), d + l, m, p + [m]))
    return None, []
for a, b in (("Conway AR", "Destin FL"), ("Conway AR", "Orlando FL"), ("Chicago IL", "Los Angeles CA"), ("New York City NY", "Miami FL"), ("Seattle WA", "Boston MA"), ("Denver CO", "Yellowstone National Park WY"), ("Little Rock AR", "Branson MO"), ("Dallas TX", "Grand Canyon Village AZ")):
    d, p = way(a, b); print(f"  {a} -> {b}: {d} mi in straight hops: {' · '.join(x[:-3] for x in p)}")
left = [n for n in names if n in towns and way("St. Louis MO", n)[0] is None]; print("not joined to the rest (Alaska only, please):", left)
T = [n for n in names if n in towns]; ix = {n: i for i, n in enumerate(T)}
json.dump({"file": "SAVE AS: roads.json, LOCATION: C:/MarvelApps/triphub/places/roads.json (made by tools/roads_build.py)", "t": [[n, *towns[n]] for n in T], "r": [[ix[a], ix[b], k] for (a, b), k in E.items()]}, open(os.path.join(H, "..", "places", "roads.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(T), "towns,", len(E), "roads")
