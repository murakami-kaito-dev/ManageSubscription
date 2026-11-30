import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:manage_subscription/core/widgets/soft_button.dart';
import 'package:manage_subscription/core/widgets/soft_header.dart';

/// ホームのヘッダー：「…」は左上、歯車は右上。タイトルは画面中央で、
/// 狭い画面ではアイコンを避けて寄る（重ならない）。
Widget _home() => MaterialApp(
      home: Scaffold(
        body: SoftHeader(
          title: 'サブスクリプション',
          leading:
              SoftIconButton(icon: Icons.more_horiz_rounded, onTap: () {}),
          onSettings: () {},
        ),
      ),
    );

void main() {
  for (final width in [320.0, 375.0, 402.0, 440.0]) {
    testWidgets('「…」は左上・歯車は右上。タイトルと重ならない（幅 $width）',
        (tester) async {
      tester.view.physicalSize = Size(width, 800);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);

      await tester.pumpWidget(_home());
      expect(tester.takeException(), isNull); // overflow しない

      final dots = tester.getRect(find.byIcon(Icons.more_horiz_rounded));
      final gear = tester.getRect(find.byIcon(Icons.settings_rounded));
      final title = tester.getRect(find.text('サブスクリプション'));

      expect(dots.center.dx, lessThan(width / 2)); // 左側
      expect(gear.center.dx, greaterThan(width / 2)); // 右側
      // タイトルは左右のアイコンのどちらにも重ならない。
      expect(title.left, greaterThanOrEqualTo(dots.right));
      expect(title.right, lessThanOrEqualTo(gear.left));
    });
  }

  testWidgets('左右が同じ幅なのでタイトルは画面中央', (tester) async {
    tester.view.physicalSize = const Size(402, 800);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(_home());
    expect(tester.getRect(find.text('サブスクリプション')).center.dx,
        closeTo(201, 1.0));
  });

  testWidgets('歯車だけのヘッダー（他タブ）もタイトルが画面中央', (tester) async {
    tester.view.physicalSize = const Size(375, 800);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);

    await tester.pumpWidget(MaterialApp(
      home: Scaffold(body: SoftHeader(title: '分析', onSettings: () {})),
    ));
    expect(tester.getRect(find.text('分析')).center.dx, closeTo(187.5, 1.0));
  });
}
