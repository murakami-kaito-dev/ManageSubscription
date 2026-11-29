import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:manage_subscription/core/utils/share_origin.dart';

void main() {
  testWidgets('shareOriginOf returns the tapped widget\'s global rect',
      (tester) async {
    late BuildContext buttonContext;
    await tester.pumpWidget(MaterialApp(
      home: Align(
        alignment: Alignment.topLeft,
        child: Padding(
          padding: const EdgeInsets.only(left: 30, top: 50),
          child: Builder(builder: (c) {
            buttonContext = c;
            return const SizedBox(width: 120, height: 44);
          }),
        ),
      ),
    ));

    expect(shareOriginOf(buttonContext),
        const Rect.fromLTWH(30, 50, 120, 44));
  });

  testWidgets('shareOriginOf falls back to a non-empty rect at screen centre',
      (tester) async {
    late BuildContext emptyContext;
    await tester.pumpWidget(MaterialApp(
      home: Center(
        child: Builder(builder: (c) {
          emptyContext = c;
          return const SizedBox.shrink(); // zero-size: unusable as an anchor
        }),
      ),
    ));

    final rect = shareOriginOf(emptyContext);
    final screen = tester.view.physicalSize / tester.view.devicePixelRatio;
    expect(rect.isEmpty, isFalse);
    expect(rect.center, screen.center(Offset.zero));
  });
}
