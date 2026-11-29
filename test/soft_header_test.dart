import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:manage_subscription/core/widgets/soft_button.dart';
import 'package:manage_subscription/core/widgets/soft_header.dart';

/// ホームのヘッダー：三点リーダは歯車の左隣。タイトルとアイコンが重ならない。
void main() {
  for (final width in [375.0, 402.0]) {
    testWidgets('actions は歯車の左隣に並び、タイトルと重ならない（幅 $width）',
        (tester) async {
      tester.view.physicalSize = Size(width, 800);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(tester.view.reset);

      await tester.pumpWidget(MaterialApp(
        home: Scaffold(
          body: SoftHeader(
            title: 'サブスクリプション',
            actions: [
              SoftIconButton(icon: Icons.more_horiz_rounded, onTap: () {}),
            ],
            onSettings: () {},
          ),
        ),
      ));
      expect(tester.takeException(), isNull); // no overflow

      final dots = tester.getRect(find.byIcon(Icons.more_horiz_rounded));
      final gear = tester.getRect(find.byIcon(Icons.settings_rounded));
      final title = tester.getRect(find.text('サブスクリプション'));

      expect(dots.right, lessThan(gear.left)); // 三点リーダ → 歯車の順
      expect(dots.left, greaterThan(width / 2)); // 右側にある
      expect(title.right, lessThanOrEqualTo(dots.left)); // 重ならない
    });
  }
}
