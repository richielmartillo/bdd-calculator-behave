from behave import given, when, then


@given("I have the numbers {a:d} and {b:d}")
def step_given_numbers(context, a, b):
    context.a = a
    context.b = b


@when("I add the numbers")
def step_when_add(context):
    context.result = context.a + context.b


@when("I add the following numbers:")
def step_when_add_table(context):
    total = 0
    for row in context.table:
        total += int(row["number"])
    context.result = total


@then("the result should be {expected:d}")
def step_then_result(context, expected):
    assert context.result == expected
