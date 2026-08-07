import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:periodontal_recall_ai/main.dart';

void main() {
  testWidgets('App renders splash screen', (WidgetTester tester) async {
    await tester.pumpWidget(const PeriodontalApp());
    await tester.pump(const Duration(milliseconds: 100));
    expect(find.byKey(const Key('splash_screen')), findsOneWidget);
  });
}
