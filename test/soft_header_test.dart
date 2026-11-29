import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:manage_subscription/core/widgets/soft_button.dart';
import 'package:manage_subscription/core/widgets/soft_header.dart';

/// ホームのヘッダー：「…」と歯車は1つのカプセル（トラック型）に入り、右上に並ぶ。
/// タイトルは可能なかぎり画面中央、狭い画面ではカプセルを避けて左へ寄る。
Widget _home() => MaterialApp(
      home: Scaffold(
        body: SoftHeader(
          title: 'サブスクリプション',
          trailing: SoftIconPill(children: [
            SoftPillIcon(icon: Icons.more_horiz_rounded, onTap: () {}),
            SoftPillIcon(icon: Icons.settings_rounded, onTap: () {}),
          ]),
        ),
      ),
    );

void main() {
  for (final width in [320.0, 375.0, 402.0, 440.0]) {
    testWidgets('カプセル内に「…」→歯車が並び、タイトルと重ならない（幅 $width）',
        (tester) async {
      tester.view.physicalSize = Size(width, 800);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);

      await tester.pumpWidget(_home());
      expect(tester.takeException(), isNull); // overflow しない

      final pill = tester.getRect(find.byType(SoftIconPill));
      final dots = tester.getRect(find.byIcon(Icons.more_horiz_rounded));
      final gear = tester.getRect(find.byIcon(Icons.settings_rounded));
      final title = tester.getRect(find.text('サブスクリプション'));

      // 両アイコンが1つのカプセルの中にあり、「…」が歯車の左。
      expect(pill.contains(dots.center), isTrue);
      expect(pill.contains(gear.center), isTrue);
      expect(dots.center.dx, lessThan(gear.center.dx));
      // カプセルは右端（ヘッダーの左右パディング 16pt ぶん内側）。
      expect(pill.right, closeTo(width - 16, 0.5));
      // タイトルはカプセルに重ならない。
      expect(title.right, lessThanOrEqualTo(pill.left));
    });
  }

  testWidgets('広い画面ではタイトルが画面中央のまま', (tester) async {
    tester.view.physicalSize = const Size(440, 800);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(_home());
    final title = tester.getRect(find.text('サブスクリプション'));
    expect(title.center.dx, closeTo(220, 1.0));
  });

  testWidgets('歯車だけのヘッダー（他タブ）はタイトルが画面中央', (tester) async {
    tester.view.physicalSize = const Size(375, 800);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(MaterialApp(
      home: Scaffold(
        body: SoftHeader(title: '分析', onSettings: () {}),
      ),
    ));
    expect(tester.getRect(find.text('分析')).center.dx, closeTo(187.5, 1.0));
  });
}
