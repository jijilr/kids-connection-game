// Deals sets in text, with the game's own code and nothing else: no pictures, no AI, no cost.
//
// The owner, 29 Nov 2026: "Can we run it without images (some lite version) such that we can
// test the underlying assumptions like peacock among domestic animals". The game never asks an
// AI for a set: it builds each one by code (BoardAssembler) from the facts about each thing. So
// dealing many sets here, from the very same code, shows what a player would meet.
//
//   flutter test tools/sim/deal_test.dart --dart-define=SIM_DATA=Assets/data --dart-define=SIM_OUT=tools/sim/out/round_0
//
// SIM_DATA holds things.json, dictionary.json, settings.json and places.json (the game's own, or
// a round's copy built from a changed catalogue). SIM_DEALS is how many sets each question of
// each place is dealt (default 40). Writes SIM_OUT/sets.json.
import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'package:flutter_test/flutter_test.dart';
import 'package:connections_game/models/dimension.dart';
import 'package:connections_game/models/game_settings.dart';
import 'package:connections_game/models/places_map.dart';
import 'package:connections_game/services/board_assembler.dart';
import 'package:connections_game/services/content_repository.dart';

const _data = String.fromEnvironment('SIM_DATA', defaultValue: 'Assets/data');
const _out = String.fromEnvironment('SIM_OUT', defaultValue: 'tools/sim/out/round_0');
const _deals = int.fromEnvironment('SIM_DEALS', defaultValue: 40);

Map<String, dynamic> _read(String file) =>
    jsonDecode(File('$_data/$file').readAsStringSync()) as Map<String, dynamic>;

void main() {
  test('deal sets in text', () {
    final repo = ContentRepository.fromData(
      ContentRepository.thingsFromJson(_read('things.json')),
      DimensionRegistry.fromJson(_read('dictionary.json')),
      GameSettings.fromJson(_read('settings.json')),
      random: Random(29),
      places: PlacesMap.fromJson(_read('places.json')),
    );
    final sets = <String, Map<String, dynamic>>{};
    final places = <Map<String, dynamic>>[];
    for (final place in repo.places.ready) {
      for (final asked in place.asks.where((a) => a.makesASet)) {
        final dim = repo.registry.byId(asked.question);
        if (dim == null) continue;
        var dealt = 0, empty = 0;
        Set<String> last = {};
        for (var i = 0; i < _deals; i++) {
          final Board? b = repo.assembler
              .makeBoard(BoardContext(filter: place.circles, dimension: dim, lastTiles: last));
          if (b == null) {
            empty++;
            continue;
          }
          dealt++;
          last = {for (final e in b.tiles) e.id};
          final groups = [
            for (final g in b.groups)
              {
                'value': g.value,
                'label': g.label,
                'things': [for (final e in g.items) e.id],
              }
          ]..sort((x, y) => '${x['value']}'.compareTo('${y['value']}'));
          for (final g in groups) {
            (g['things'] as List).sort();
          }
          final key = '${place.id}|${dim.id}|${groups.map((g) => (g['things'] as List).join(',')).join('|')}';
          final s = sets.putIfAbsent(
              key,
              () => {
                    'place': place.id,
                    'place_name': place.name,
                    'question': dim.id,
                    'wording': dim.question,
                    'groups': groups,
                    'dealt': 0,
                  });
          s['dealt'] = (s['dealt'] as int) + 1;
        }
        places.add({'place': place.id, 'question': dim.id, 'dealt': dealt, 'could_not': empty});
      }
    }
    final names = {
      for (final e in repo.entities) e.id: {'name': e.label, 'fields': e.fields}
    };
    Directory(_out).createSync(recursive: true);
    File('$_out/sets.json').writeAsStringSync(const JsonEncoder.withIndent(' ').convert({
      'data': _data,
      'deals_per_question': _deals,
      'places': places,
      'things': names,
      'sets': sets.values.toList(),
    }));
    // ignore: avoid_print
    print('dealt ${places.fold<int>(0, (n, p) => n + (p['dealt'] as int))} sets, '
        '${sets.length} different, at ${places.length} questions of places');
    expect(sets, isNotEmpty);
  });
}
