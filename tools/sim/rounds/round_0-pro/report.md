# The text simulation, round 0-pro

No pictures. The game's own code dealt the sets; OpenAI checked the facts behind them and played a sample of the sets from the names alone. See `tools/sim/README.md`.

| | |
|---|---|
| Facts checked | 1332 |
| Answered the same, blind | 1265 |
| **Stored answer wrong** (the checker kept its own when shown both) | **51** (3.8%) |
| Unclear (both fair, or neither) | 2 |
| Sets dealt (as the game deals them) | 680 (569 different) |
| **Sets with at least one wrong member** | **135** (19.9%) |
| Sets the solver sorted exactly | 0 of 0 (0.0%) |
| Spent (at most) | Rs 9.2 of Rs 50 |

## Where the wrong sets are

| Place | Question | Sets dealt | With a wrong member |
|---|---|---|---|
| Birds | Is it mostly a pet, a farm animal or a wild animal? | 40 | 40 (100%) |
| Dinosaurs | What kind of dinosaur is it? | 40 | 36 (90%) |
| Animals | Is it mostly a pet, a farm animal or a wild animal? | 40 | 16 (40%) |
| Animals | What kind of animal is it? | 40 | 15 (38%) |
| Plants | What kind of plant is it? | 40 | 15 (38%) |
| Things people make | What do we use it for? | 40 | 13 (32%) |
| Plants | Which part of the plant do we eat? | 40 | 0 (0%) |
| Things in nature that are not alive | What kind of thing in nature is it? | 40 | 0 (0%) |
| Mammals | Is it mostly a pet, a farm animal or a wild animal? | 40 | 0 (0%) |
| Wild animals on land | What kind of animal is it? | 40 | 0 (0%) |
| Vegetable plants | Which part of the plant do we eat? | 40 | 0 (0%) |
| Vehicles | Where does it travel? | 40 | 0 (0%) |
| Toys | How do we mostly play with it? | 40 | 0 (0%) |
| Things in the house | What kind of thing in the house is it? | 40 | 0 (0%) |
| Buildings | What do people mostly do there? | 40 | 0 (0%) |
| Wild animals on land | What does this animal mostly eat? | 40 | 0 (0%) |
| Make music with it | How does this toy make its sound? | 40 | 0 (0%) |

## Wrong facts

| Thing | Question | Stored | Checker | Why |
|---|---|---|---|---|
| Kronosaurus | What kind of animal is it? | Dinosaurs | Reptiles | Kronosaurus is a marine reptile, not a dinosaur. |
| Mixosaurus | What kind of animal is it? | Dinosaurs | Reptiles | Mixosaurus is a marine reptile, not a dinosaur. |
| Mosasaurus | What kind of animal is it? | Dinosaurs | Reptiles | Mosasaurus is a marine reptile, not a dinosaur. |
| Tylosaurus | What kind of animal is it? | Dinosaurs | Reptiles | Tylosaurus is a marine reptile, not a dinosaur. |
| Spinosaurus | What kind of dinosaur is it? | Land hunters | Swimmers | Spinosaurus was semi-aquatic, so swimmers. |
| Broom | What do we use it for? | Things in the house | Tools | A broom is a tool for sweeping. |
| Dustpan | What do we use it for? | Things in the house | Tools | A dustpan is a tool for collecting dust. |
| Mop | What do we use it for? | Things in the house | Tools | A mop is a tool for cleaning floors. |
| Organ | What do we use it for? | Toys | does not apply | An organ is a musical instrument, not a toy. |
| Pan pipes | What do we use it for? | Toys | does not apply | Pan pipes are a musical instrument, not a toy. |
| Recorder | What do we use it for? | Toys | does not apply | A recorder is a musical instrument, not a toy. |
| Scrub brush | What do we use it for? | Things in the house | Tools | A scrub brush is a tool for cleaning. |
| Sitar | What do we use it for? | Toys | does not apply | A sitar is a musical instrument, not a toy. |
| Subway | What do we use it for? | Buildings | Vehicles | Subway is a transportation system, so vehicles. |
| Backwater | What kind of thing in nature is it? | Places on land | Water | A backwater is a stagnant body of water. |
| Bay | What kind of thing in nature is it? | Places on land | Water | A bay is a body of water, not land. |
| Marsh | What kind of thing in nature is it? | Places on land | Water | A marsh is a wetland, primarily water. |
| Mire | What kind of thing in nature is it? | Rocks and soil | Water | A mire is a boggy wetland, water. |
| Rain | What kind of thing in nature is it? | more than one | Water | Rain is water falling from clouds. |
| Runoff | What kind of thing in nature is it? | Rocks and soil | Water | Runoff is water flowing over land. |
| Sewage | What kind of thing in nature is it? | Rocks and soil | Water | Sewage is mostly water with waste. |
| Slush | What kind of thing in nature is it? | Rocks and soil | Water | Slush is melting snow, mostly water. |
| Waterfall | What kind of thing in nature is it? | Places on land | Water | A waterfall is falling water. |
| Curry leaf plant | What kind of plant is it? | Vegetable plants | Trees | Curry leaf plant is a small tree. |
| Drumstick plant | What kind of plant is it? | Vegetable plants | Trees | Drumstick plant is a tree. |
| Maize plant | What kind of plant is it? | Vegetable plants | Grasses and grains | Maize is a grass and grain. |
| Gumbo | What kind of thing is it? | Things in nature that are not alive | Things people make | Gumbo is a stew made by people. |
| Paddy field | What kind of thing is it? | Things in nature that are not alive | Things people make | A paddy field is cultivated by people. |
| Sponge | What kind of thing is it? | Things people make | Animals | A sponge is an animal. |
| Ashoka tree | Which part of the plant do we eat? | The leaves | does not apply | Ashoka tree is not eaten. |
| Banyan tree | Which part of the plant do we eat? | The leaves | does not apply | Banyan tree is not eaten. |
| Bougainvillea plant | Which part of the plant do we eat? | The leaves | does not apply | Bougainvillea is not eaten. |
| Coconut tree | Which part of the plant do we eat? | more than one | The fruit | We eat coconut fruit. |
| Dahlia plant | Which part of the plant do we eat? | The leaves | does not apply | Dahlia is not eaten. |
| Gulmohar tree | Which part of the plant do we eat? | The leaves | does not apply | Gulmohar is not eaten. |
| Hibiscus plant | Which part of the plant do we eat? | The leaves | does not apply | Hibiscus is not commonly eaten. |
| Khus grass | Which part of the plant do we eat? | The leaves | What grows under the ground | Khus roots are used for their aromatic oil. |
| Marigold plant | Which part of the plant do we eat? | The leaves | does not apply | Marigold is not typically eaten. |
| Peepal tree | Which part of the plant do we eat? | The leaves | does not apply | Peepal leaves are not commonly eaten. |
| Reed | Which part of the plant do we eat? | The leaves | does not apply | Reed is not typically eaten. |
| Silk cotton tree | Which part of the plant do we eat? | The leaves | does not apply | Silk cotton tree leaves are not eaten. |
| Teak tree | Which part of the plant do we eat? | The leaves | does not apply | Teak leaves are not eaten. |
| Crane | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | Crane is a wild bird on land. |
| Goldfish | Is it mostly a pet, a farm animal or a wild animal? | more than one | Pets at home | Goldfish are commonly kept as pets in home aquariums. |
| Peacock | Is it mostly a pet, a farm animal or a wild animal? | Farm animals | Wild animals on land | Peacocks are typically wild birds, not farm animals. |
| Pigeon | Is it mostly a pet, a farm animal or a wild animal? | more than one | Wild animals on land | Pigeons are mostly wild in cities, not pets. |
| Crane | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | Cranes are wading birds but mostly found on land, not water. |
| Heron | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | Herons are wading birds, typically seen on land near water. |
| Ibis | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | Ibises are wading birds, mostly on land, not in water. |
| Peacock | Is it mostly a pet, a farm animal or a wild animal? | Farm animals | Wild animals on land | Peacocks are wild birds, not farm animals. |
| Stork | Is it mostly a pet, a farm animal or a wild animal? | Wild animals in water | Wild animals on land | Storks are wading birds, mostly on land, not in water. |

## Unclear facts (both fair, or neither)

| Thing | Question | Stored | Checker | Why |
|---|---|---|---|---|
| Mustard plant | Which part of the plant do we eat? | The leaves | The seeds | both: Mustard seeds and leaves are both commonly eaten. |
| Plateau | What is the land mostly like there? | Flat land | High land | both: Plateaus are high and flat. |

## By question

| Question | Facts | Wrong |
|---|---|---|
| Which part of the plant do we eat? (`part_we_eat`) | 43 | 13 (30%) |
| What kind of thing in nature is it? (`kind_of_nature`) | 69 | 9 (13%) |
| What do we use it for? (`kind_of_made_thing`) | 117 | 9 (8%) |
| Is it mostly a pet, a farm animal or a wild animal? (`pet_farm_or_wild_of_bird`) | 22 | 5 (23%) |
| What kind of animal is it? (`kind_of_animal`) | 139 | 4 (3%) |
| Is it mostly a pet, a farm animal or a wild animal? (`pet_farm_or_wild`) | 79 | 4 (5%) |
| What kind of thing is it? (`kind_of_thing`) | 376 | 3 (1%) |
| What kind of plant is it? (`kind_of_plant`) | 50 | 3 (6%) |
| What kind of dinosaur is it? (`kind_of_dinosaur`) | 46 | 1 (2%) |
| Is it extinct or still living? (`extinct`) | 167 | 0 (0%) |
| What does this animal mostly eat? (`what_it_eats`) | 18 | 0 (0%) |
| Where does it travel? (`where_it_travels`) | 19 | 0 (0%) |
| What do people mostly do there? (`what_people_do_there`) | 25 | 0 (0%) |
| Is it a dinosaur to a scientist? (`dinosaur_academic`) | 35 | 0 (0%) |
| What is the land mostly like there? (`shape_of_the_land`) | 28 | 0 (0%) |
| How do we mostly play with it? (`how_we_play_with_it`) | 44 | 0 (0%) |
| Is it a tree to a scientist? (`tree_academic`) | 7 | 0 (0%) |
| How does this toy make its sound? (`how_it_makes_sound`) | 25 | 0 (0%) |
| What kind of thing in the house is it? (`kind_of_house_thing`) | 22 | 0 (0%) |
| What kind of plant is it to a scientist? (`kind_of_plant_academic`) | 1 | 0 (0%) |

## By where the facts came from

| Source | Facts | Wrong |
|---|---|---|
| job:grounded+checked | 481 | 6 (1%) |
| deepseek:drafted+checked | 343 | 6 (2%) |
| not recorded | 306 | 30 (10%) |
| owner:list | 170 | 5 (3%) |
| job:grounded+checked, approved by the owner | 23 | 4 (17%) |
| deepseek:drafted+checked, approved by the owner | 9 | 0 (0%) |

## Sets the solver sorted another way (a sample)

