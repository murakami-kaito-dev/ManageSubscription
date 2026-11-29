import 'package:flutter/widgets.dart';

/// The on-screen rect the OS share sheet should anchor to (`sharePositionOrigin`
/// of share_plus): the tapped widget's global rect.
///
/// Always pass this to every `Share.*` call. Since iOS 26 the share sheet is a
/// popover on iPhone too, and share_plus 10.x then rejects a missing / empty
/// origin with an error instead of presenting — which looked like "tapping the
/// button does nothing" (CSV export, 2026-11). Falls back to a 1pt rect at the
/// screen centre when [context] has no laid-out box, so the result is never
/// empty and always inside the root view.
Rect shareOriginOf(BuildContext context) {
  final box = context.findRenderObject();
  if (box is RenderBox && box.hasSize && !box.size.isEmpty) {
    return box.localToGlobal(Offset.zero) & box.size;
  }
  final screen = MediaQuery.sizeOf(context);
  return Rect.fromCenter(
      center: screen.center(Offset.zero), width: 1, height: 1);
}
