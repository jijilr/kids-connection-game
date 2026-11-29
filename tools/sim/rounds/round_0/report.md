# The text simulation, round 0

No pictures. The game's own code dealt the sets; OpenAI checked the facts behind them and played a sample of the sets from the names alone. See `tools/sim/README.md`.

| | |
|---|---|
| Facts checked | 1332 |
| Answered the same, blind | 1253 |
| **Stored answer wrong** (the checker kept its own when shown both) | **57** (4.3%) |
| Unclear (both fair, or neither) | 17 |
| Sets dealt (as the game deals them) | 680 (569 different) |
| **Sets with at least one wrong member** | **213** (31.3%) |
| Sets the solver sorted exactly | 32 of 49 (65.3%) |
| Spent (at most) | Rs 48.0 of Rs 50 |

## Where the wrong sets are

| Place | Question | Sets dealt | With a wrong member |
|---|---|---|---|
| Plants | What kind of plant is it? | 40 | 40 (100%) |
| Birds | Is it mostly a pet, a farm animal or a wild animal? | 40 | 40 (100%) |
| Toys | How do we mostly play with it? | 40 | 40 (100%) |
| Dinosaurs | What kind of dinosaur is it? | 40 | 36 (90%) |
| Animals | Is it mostly a pet, a farm animal or a wild animal? | 40 | 26 (65%) |
| Animals | What kind of animal is it? | 40 | 22 (55%) |
| Things people make | What do we use it for? | 40 | 9 (22%) |
| Plants | Which part of the plant do we eat? | 40 | 0 (0%) |
| Things in nature that are not alive | What kind of thing in nature is it? | 40 | 0 (0%) |
| Mammals | Is it mostly a pet, a farm animal or a wild animal? | 40 | 0 (0%) |
| Wild animals on land | What kind of animal is it? | 40 | 0 (0%) |
| Vegetable plants | Which part of the plant do we eat? | 40 | 0 (0%) |
| Vehicles | Where does it travel? | 40 | 0 (0%) |
| Things in the house | What kind of thing in the house is it? | 40 | 0 (0%) |
| Buildings | What do people mostly do there? | 40 | 0 (0%) |
| Wild animals on land | What does this animal mostly eat? | 40 | 0 (0%) |
| Make music with it | How does this toy make its sound? | 40 | 0 (0%) |

## Wrong facts

| Thing | Question | Stored | Checker | Why |
|---|---|---|---|---|
| Balloon | How do we mostly play with it? | Fly it in the wind | Throw, kick or bat it | Most play with balloons involves batting, throwing, or kicking, not flying in wind. |
| Elasmosaurus | What kind of animal is it? | Dinosaurs | Reptiles | Elasmosaurus is a marine reptile, not a dinosaur. |
| Kronosaurus | What kind of animal is it? | Dinosaurs | Reptiles | Kronosaurus is a marine reptile, not a dinosaur. |
| Mixosaurus | What kind of animal is it? | Dinosaurs | Reptiles | Mixosaurus is a marine reptile, not a dinosaur. |
| Mosasaurus | What kind of animal is it? | Dinosaurs | Reptiles | Mosasaurus is a marine reptile, not a dinosaur. |
| Pteranodon | What kind of animal is it? | Dinosaurs | more than one | Pteranodon is not a dinosaur, but fits more than one animal group (pterosaur, reptile). |
| Tylosaurus | What kind of animal is it? | Dinosaurs | Reptiles | Tylosaurus is a marine reptile, not a dinosaur. |
| Spinosaurus | What kind of dinosaur is it? | Land hunters | Swimmers | Spinosaurus is known for swimming; it's a semi-aquatic dinosaur. |
| Banjo | What do we use it for? | Toys | Things in the house | Banjo is mostly used as a musical instrument in the house, not a toy. |
| Cymbals | What do we use it for? | Toys | Things in the house | Cymbals are musical instruments, usually kept/used in the house. |
| Drum | What do we use it for? | Toys | Things in the house | Drums are musical instruments, mostly used in the house. |
| Organ | What do we use it for? | Toys | Things in the house | Organs are musical instruments, mostly found/used in the house. |
| Pan pipes | What do we use it for? | Toys | Things in the house | Pan pipes are musical instruments, mostly used in the house. |
| Sitar | What do we use it for? | Toys | Things in the house | A sitar is a musical instrument, not a toy; used in the house for music. |
| Subway | What do we use it for? | Buildings | Vehicles | A subway is a vehicle for transportation, not a building. |
| Tambourine | What do we use it for? | Toys | Things in the house | A tambourine is a musical instrument, mainly used for music, not as a toy. |
| Triangle | What do we use it for? | Toys | Things in the house | A triangle is a musical instrument, mainly used for music, not as a toy. |
| Trumpet | What do we use it for? | Toys | Things in the house | A trumpet is a musical instrument, mainly used for music, not as a toy. |
| Ukulele | What do we use it for? | Toys | Things in the house | A ukulele is a musical instrument, mainly used for music, not as a toy. |
| Violin | What do we use it for? | Toys | Things in the house | A violin is a musical instrument, mainly used for music, not as a toy. |
| Backwater | What kind of thing in nature is it? | Places on land | Water | A backwater is a type of water, not a place on land. |
| Bay | What kind of thing in nature is it? | Places on land | Water | A bay is mostly a body of water, not land. |
| Runoff | What kind of thing in nature is it? | Rocks and soil | Water | Runoff is mostly water flowing over land. |
| Sewage | What kind of thing in nature is it? | Rocks and soil | Water | Sewage is mostly water with waste in it. |
| Waterfall | What kind of thing in nature is it? | Places on land | Water | A waterfall is mostly water, not land. |
| Banana plant | What kind of plant is it? | Trees | more than one | Banana plants are both herbs and trees, so 'fits more than one' is correct. |
| Maize plant | What kind of plant is it? | Vegetable plants | Grasses and grains | Maize is a grass/grain, not a vegetable plant. |
| Gumbo | What kind of thing is it? | Things in nature that are not alive | Things people make | Gumbo is a dish people make, not a natural object. |
| Paddy field | What kind of thing is it? | Things in nature that are not alive | Plants | A paddy field is mostly rice plants, not just non-living nature. |
| Sewage | What kind of thing is it? | Things in nature that are not alive | Things people make | Sewage is created by people, not naturally occurring. |
| Ashoka tree | Which part of the plant do we eat? | The leaves | does not apply | We do not eat any part of the Ashoka tree; 'does not apply' is correct. |
| Banyan tree | Which part of the plant do we eat? | The leaves | does not apply | We do not eat any part of the Banyan tree; 'does not apply' is correct. |
| Bougainvillea plant | Which part of the plant do we eat? | The leaves | does not apply | Bougainvillea is not eaten; neither leaves nor other parts are commonly consumed. |
| Coconut tree | Which part of the plant do we eat? | more than one | The fruit | We mostly eat the fruit (coconut) of the coconut tree. |
| Dahlia plant | Which part of the plant do we eat? | The leaves | does not apply | Dahlia is not commonly eaten; its leaves are not a food. |
| Drumstick plant | Which part of the plant do we eat? | The seeds | more than one | We eat both leaves and seeds (drumsticks), so more than one part fits. |
| Gulmohar tree | Which part of the plant do we eat? | The leaves | does not apply | Gulmohar is not eaten; neither leaves nor other parts are food. |
| Hibiscus plant | Which part of the plant do we eat? | The leaves | does not apply | Hibiscus is not commonly eaten; leaves are not a usual food. |
| Jasmine plant | Which part of the plant do we eat? | The leaves | does not apply | Jasmine is not eaten; neither leaves nor other parts are food. |
| Khus grass | Which part of the plant do we eat? | The leaves | What grows under the ground | Khus (vetiver) roots are used, not leaves, for culinary or aromatic purposes. |
| Marigold plant | Which part of the plant do we eat? | The leaves | does not apply | Marigold is not eaten; neither leaves nor other parts are food. |
| Peepal tree | Which part of the plant do we eat? | The leaves | does not apply | Peepal tree leaves are not commonly eaten. |
| Reed | Which part of the plant do we eat? | The leaves | does not apply | Reed leaves are not commonly eaten. |
| Silk cotton tree | Which part of the plant do we eat? | The leaves | does not apply | Silk cotton tree parts are not commonly eaten. |
| Teak tree | Which part of the plant do we eat? | The leaves | does not apply | Teak tree leaves are not eaten; it's valued for wood. |
| Anaconda | Is it mostly a pet, a farm animal or a wild animal? | Wild animals on land | Wild animals in water | Anacondas are wild animals that live mostly in water. |
| Crane | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | Cranes are wild animals mostly found on land, not in water. |
| Goldfish | Is it mostly a pet, a farm animal or a wild animal? | more than one | Pets at home | Goldfish are mostly kept as pets at home. |
| Peacock | Is it mostly a pet, a farm animal or a wild animal? | Farm animals | Wild animals on land | Peacocks are mostly wild animals on land, not farm animals. |
| Seagull | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | Seagulls are mostly wild animals found on land (coasts, cities). |
| Crane | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | Cranes are wild animals found on land, not pets or farm animals. |
| Finch | Is it mostly a pet, a farm animal or a wild animal? | Pets at home | Wild animals on land | Finches are mostly wild, though some are kept as pets. |
| Ibis | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | Ibises are mostly wild land animals, not aquatic. |
| Peacock | Is it mostly a pet, a farm animal or a wild animal? | Farm animals | Wild animals on land | Peacocks are mostly wild land animals, not farm animals. |
| Stork | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | Storks are mostly wild land animals, not aquatic. |
| Coconut tree | Is it a tree to a scientist? | more than one | A true tree | Coconut tree is a true tree to scientists. |
| Curry leaf plant | Is it a tree to a scientist? | A true tree | Not a tree to a scientist | Curry leaf plant is a shrub, not a true tree. |

## Unclear facts (both fair, or neither)

| Thing | Question | Stored | Checker | Why |
|---|---|---|---|---|
| Pterodactylus | What kind of animal is it? | Dinosaurs | more than one | neither: Pterodactylus is a pterosaur, not a dinosaur; 'fits more than one' is too vague. |
| Quetzalcoatlus | What kind of animal is it? | Dinosaurs | more than one | neither: Quetzalcoatlus is a pterosaur, not a dinosaur; 'fits more than one' is too vague. |
| Rhamphorhynchus | What kind of animal is it? | Dinosaurs | more than one | neither: Rhamphorhynchus is a pterosaur, not a dinosaur; 'fits more than one' is too vague. |
| Recorder | What do we use it for? | Toys | Things in the house | both: Recorders are both toys and musical instruments for the house. |
| Scrub brush | What do we use it for? | Things in the house | Tools | both: Scrub brushes are both household items and tools. |
| Marsh | What kind of thing in nature is it? | Places on land | Water | both: A marsh is both wetland (water) and land; fits both. |
| Chalk | What kind of thing is it? | Things in nature that are not alive | Things people make | both: Chalk is natural (limestone) but also often made by people for writing. |
| Organ | What kind of thing is it? | Things people make | Animals | neither: Organs are parts of animals, not animals or things people make. |
| Sludge | What kind of thing is it? | Things in nature that are not alive | Things people make | both: Sludge can be natural or made by people (e.g., in treatment plants). |
| Sponge | What kind of thing is it? | Things people make | Animals | both: Sponges are both animals (sea sponges) and things people make (synthetic sponges). |
| Mustard plant | Which part of the plant do we eat? | The leaves | The seeds | both: We eat both mustard leaves (greens) and seeds (spice/oil) commonly. |
| Penguin | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | both: Penguins are wild animals that live on land and in water. |
| Tortoise | Is it mostly a pet, a farm animal or a wild animal? | Wild animals on land | Pets at home | both: Tortoises are commonly wild and also kept as pets. |
| Pelican | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | both: Pelicans live on land and water; both fit. |
| Pigeon | Is it mostly a pet, a farm animal or a wild animal? | more than one | Wild animals on land | both: Pigeons are wild but also kept as pets; both fit. |
| Seagull | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | both: Seagulls are wild on land and water; both fit. |
| Plateau | What is the land mostly like there? | Flat land | High land | both: Plateaus are both flat and high compared to surrounding land. |

## By question

| Question | Facts | Wrong |
|---|---|---|
| Which part of the plant do we eat? (`part_we_eat`) | 43 | 15 (35%) |
| What do we use it for? (`kind_of_made_thing`) | 117 | 12 (10%) |
| What kind of animal is it? (`kind_of_animal`) | 139 | 6 (4%) |
| What kind of thing in nature is it? (`kind_of_nature`) | 69 | 5 (7%) |
| Is it mostly a pet, a farm animal or a wild animal? (`pet_farm_or_wild_of_bird`) | 22 | 5 (23%) |
| Is it mostly a pet, a farm animal or a wild animal? (`pet_farm_or_wild`) | 79 | 5 (6%) |
| What kind of thing is it? (`kind_of_thing`) | 376 | 3 (1%) |
| Is it a tree to a scientist? (`tree_academic`) | 7 | 2 (29%) |
| What kind of plant is it? (`kind_of_plant`) | 50 | 2 (4%) |
| What kind of dinosaur is it? (`kind_of_dinosaur`) | 46 | 1 (2%) |
| How do we mostly play with it? (`how_we_play_with_it`) | 44 | 1 (2%) |
| Is it extinct or still living? (`extinct`) | 167 | 0 (0%) |
| Where does it travel? (`where_it_travels`) | 19 | 0 (0%) |
| Is it a dinosaur to a scientist? (`dinosaur_academic`) | 35 | 0 (0%) |
| What kind of plant is it to a scientist? (`kind_of_plant_academic`) | 1 | 0 (0%) |
| What does this animal mostly eat? (`what_it_eats`) | 18 | 0 (0%) |
| What do people mostly do there? (`what_people_do_there`) | 25 | 0 (0%) |
| What is the land mostly like there? (`shape_of_the_land`) | 28 | 0 (0%) |
| How does this toy make its sound? (`how_it_makes_sound`) | 25 | 0 (0%) |
| What kind of thing in the house is it? (`kind_of_house_thing`) | 22 | 0 (0%) |

## By where the facts came from

| Source | Facts | Wrong |
|---|---|---|
| job:grounded+checked | 481 | 9 (2%) |
| deepseek:drafted+checked | 343 | 7 (2%) |
| not recorded | 306 | 32 (10%) |
| owner:list | 170 | 8 (5%) |
| job:grounded+checked, approved by the owner | 23 | 1 (4%) |
| deepseek:drafted+checked, approved by the owner | 9 | 0 (0%) |

## Sets the solver sorted another way (a sample)

- **Animals**, "Is it mostly a pet, a farm animal or a wild animal?": the game's groups Farm animals: Cow, Goat, Hen, Peacock; Pets at home: Budgie, Cat, Parrot, Rabbit; Wild animals on land: Honeybee, House lizard, Tarantula, Wolf; Wild animals in water: Catla fish, Seagull, Turtle, Whale. The solver: Pet: Budgie, Parrot, Rabbit, Cat; Farm animal: Goat, Cow, Hen, Catla fish; Wild animal: House lizard, Seagull, Tarantula, Wolf; Other wild animal: Turtle, Peacock, Whale, Honeybee
- **Animals**, "Is it mostly a pet, a farm animal or a wild animal?": the game's groups Farm animals: Duck, Goat, Hen, Pig; Pets at home: Budgie, Dog, Lovebird, Rabbit; Wild animals on land: Crow, House lizard, Monkey, Scorpion; Wild animals in water: Catla fish, Dolphin, Seagull, Turtle. The solver: Pet: Dog, Lovebird, Turtle, Rabbit; Farm animal: Duck, Goat, Hen, Pig; Wild animal: Scorpion, House lizard, Monkey, Crow; Wild animal: Catla fish, Seagull, Budgie, Dolphin
- **Animals**, "Is it mostly a pet, a farm animal or a wild animal?": the game's groups Farm animals: Duck, Goat, Pig, Turkey; Pets at home: Canary, Dog, Lovebird, Rabbit; Wild animals on land: Eagle, House lizard, Lion, Scorpion; Wild animals in water: Pelican, Seal, Shark, Turtle. The solver: Pet: Lovebird, Rabbit, Canary, Dog; Farm animal: Pig, Turkey, Duck, Goat; Wild animal: House lizard, Eagle, Pelican, Lion; Wild animal (mostly wild but sometimes kept): Shark, Scorpion, Seal, Turtle
- **Birds**, "Is it mostly a pet, a farm animal or a wild animal?": the game's groups Farm animals: Duck, Hen, Peacock, Turkey; Pets at home: Budgie, Canary, Lovebird, Parrot; Wild animals on land: Crow, Eagle, Owl, Sparrow; Wild animals in water: Crane, Pelican, Penguin, Seagull. The solver: Pet: Lovebird, Canary, Budgie, Parrot; Farm animal: Duck, Hen, Turkey, Penguin; Wild animal: Crow, Peacock, Pelican, Seagull; Wild animal: Owl, Sparrow, Crane, Eagle
- **Dinosaurs**, "What kind of dinosaur is it?": the game's groups Flyers: Pteranodon, Pterodactyl, Quetzalcoatlus, Rhamphorhynchus; Land grazers: Ankylosaurus, Diplodocus, Pachycephalosaurus, Triceratops; Land hunters: Allosaurus, Spinosaurus, T. rex, Velociraptor; Swimmers: Elasmosaurus, Kronosaurus, Plesiosaurus, Tylosaurus. The solver: Pterosaurs: Pterodactyl, Rhamphorhynchus, Pteranodon, Quetzalcoatlus; Theropods: T. rex, Velociraptor, Allosaurus, Spinosaurus; Sauropods: Diplodocus, Plesiosaurus, Kronosaurus, Tylosaurus; Ornithischians: Ankylosaurus, Pachycephalosaurus, Triceratops, Elasmosaurus
- **Mammals**, "Is it mostly a pet, a farm animal or a wild animal?": the game's groups Farm animals: Cow, Goat, Horse, Pig; Pets at home: Cat, Dog, Hamster, Rabbit; Wild animals on land: Hedgehog, Leopard, Raccoon, Zebra; Wild animals in water: Dolphin, Otter, Walrus, Whale. The solver: Pet: Hamster, Rabbit, Dog, Cat; Farm animal: Horse, Pig, Cow, Goat; Wild animal: Otter, Zebra, Leopard, Raccoon; Mostly wild but sometimes kept in captivity: Whale, Dolphin, Walrus, Hedgehog
- **Wild animals on land**, "What does this animal mostly eat?": the game's groups Eats plants and meat: Bear, Chimpanzee, Monkey, Raccoon; Eats mostly insects: Anteater, Armadillo, Hedgehog, Meerkat; Eats only meat: Cheetah, Leopard, Tiger, Wolf; Eats only plants: Deer, Elephant, Giraffe, Zebra. The solver: Carnivore: Tiger, Wolf, Leopard, Cheetah; Herbivore: Deer, Elephant, Zebra, Giraffe; Omnivore: Chimpanzee, Hedgehog, Bear, Raccoon; Insectivore: Armadillo, Meerkat, Anteater, Monkey
- **Things people make**, "What do we use it for?": the game's groups Buildings: Church, Hospital, Metro station, Shop; Things in the house: Soap, Spoon, Table, Television; Toys: Building blocks, Recorder, Toy car, Toy phone; Vehicles: Auto-rickshaw, Metro train, Rocket, Ship. The solver: Transportation: Ship, Metro train, Rocket, Auto-rickshaw; Entertainment: Recorder, Television, Building blocks, Toy car; Places for services or activities: Shop, Metro station, Hospital, Church; Household items: Soap, Toy phone, Spoon, Table
- **Things people make**, "What do we use it for?": the game's groups Buildings: Airport, Clinic, Footbridge, School; Tools: Axe, Hammer, Saw, Screwdriver; Toys: Magnetic tiles, Paper plane, Drum, Toy kitchen set; Vehicles: Bus, Canoe, Hot-air balloon, Steam engine. The solver: Transportation: Footbridge, Airport, Canoe, Bus; Tools: Axe, Saw, Screwdriver, Hammer; Education: Paper plane, Toy kitchen set, Magnetic tiles, School; Health and medical care: Steam engine, Clinic, Drum, Hot-air balloon
- **Buildings**, "What do people mostly do there?": the game's groups Buy and sell: Bakery, Mall, Market, Supermarket; Cross over or climb up: Bridge, Flyover, Footbridge, Tower; Pray: Church, Gurudwara, Mosque, Temple; Start a journey: Airport, Metro station, Port, Railway station. The solver: Travel or commute: Railway station, Flyover, Metro station, Bridge; Worship: Gurudwara, Temple, Church, Mosque; Shopping: Supermarket, Bakery, Mall, Market; Transport or transit hubs: Port, Footbridge, Tower, Airport
- **Things in the house**, "What kind of thing in the house is it?": the game's groups Things to clean with: Bucket, Dustpan, Soap, Sponge; Things to eat and drink with: Cup, Glass, Plate, Spoon; Things that run on electricity: Electric iron, Fridge, Light bulb, Television; Furniture: Bed, Chair, Cupboard, Table. The solver: Kitchen items: Spoon, Sponge, Fridge, Plate; Furniture: Cupboard, Bed, Table, Chair; Cleaning items: Dustpan, Soap, Bucket, Sponge; Household appliances and utilities: Television, Electric iron, Light bulb, Glass
- **Toys**, "How do we mostly play with it?": the game's groups Build or make with it: Building blocks, Magnetic tiles, Sand mould, Stacking rings; Fly it in the wind: Balloon, Kite, Paper plane, Windmill toy; Make music with it: Banjo, Kazoo, Toy accordion, Triangle; Cuddle it or play pretend: Doll, Teddy bear, Toy kitchen set, Toy phone. The solver: By blowing into it: Kazoo, Triangle, Banjo, Windmill toy; By pretending or role-playing: Teddy bear, Doll, Toy phone, Toy kitchen set; By building or stacking: Stacking rings, Building blocks, Sand mould, Magnetic tiles; By flying or moving in air: Kite, Paper plane, Balloon, Toy accordion
- **Toys**, "How do we mostly play with it?": the game's groups Build or make with it: Building blocks, Magnetic tiles, Sand mould, Stacking rings; Fly it in the wind: Balloon, Kite, Paper plane, Windmill toy; Make music with it: Harmonica, Harp, Toy accordion, Xylophone; Cuddle it or play pretend: Doctor set, Doll, Teddy bear, Toy kitchen set. The solver: By blowing: Balloon, Paper plane, Kite, Toy accordion; By building or stacking: Magnetic tiles, Building blocks, Stacking rings, Sand mould; By playing pretend or role-playing: Doll, Toy kitchen set, Teddy bear, Doctor set; By playing music: Xylophone, Harmonica, Harp, Windmill toy
- **Make music with it**, "How does this toy make its sound?": the game's groups Blow into it: Harmonica, Kazoo, Pan pipes, Flute; Hit it to make sound: Cymbals, Drum, Xylophone, Triangle; Pluck or strum strings: Banjo, Harp, Lute, Ukulele; Press keys to play: Toy accordion, Toy organ, Piano, Toy synthesizer. The solver: String vibration: Harp, Lute, Ukulele, Banjo; Air vibration: Piano, Flute, Harmonica, Pan pipes; Percussion: Xylophone, Triangle, Drum, Cymbals; Electronic or other sound production: Kazoo, Toy accordion, Toy synthesizer, Toy organ
- **Plants**, "What kind of plant is it?": the game's groups Flowers: Lotus, Marigold, Rose, Sunflower; Grasses and grains: Bamboo, Grass, Sugarcane, Wheat; Trees: Banana plant, Coconut tree, Mango tree, Neem tree; Vegetable plants: Carrot plant, Fenugreek plant, Maize plant, Tomato plant. The solver: Tree: Coconut tree, Neem tree, Bamboo, Mango tree; Flower: Marigold, Lotus, Sunflower, Rose; Grass: Grass, Wheat, Sugarcane, Maize plant; Vegetable/Herb/Plant: Banana plant, Fenugreek plant, Carrot plant, Tomato plant
