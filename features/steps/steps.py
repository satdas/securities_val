from behave import *


@given("Total asset value = 100% and Security Type = {text}")
def step_impl(context,text):
    print("Total asset value = 100% and Security Type =",text)

@given("Target % = {txt1} and unit Price = {txt2} and Current % = {txt3} and Target variance = {txt4}")
def step_impl(context,txt1,txt2,txt3,txt4):
    print("Target % = ",txt1,"% and unit Price = ",txt2,"and Current % = ",txt3,"% and Target variance = ",txt4)
    context.xy = [txt1,txt2,txt3,txt4]
    print(context.xy)




@then("{text5} shares to {text7} to achieve 0 target variance for {text8}")
def step_impl(context,text5,text7,text8):
    if text7 == "buy":
        result1 = round(int(context.xy[0])*100000/(int(context.xy[1])*100)-int(context.xy[2]) * 100000 / (int(context.xy[1])*100))
        assert text5 == str(result1)
    elif text7 == "sell":
        result2 = round(int(context.xy[2]) * 100000 / (int(context.xy[1]) * 100) - int(context.xy[0]) * 100000 / (
                    int(context.xy[1]) * 100))
        assert text5 == str(result2)
    else:
        assert int(text5) == int(context.xyz[2]) - int(context.xyz[0])

@given("Target % = {txt1} and unit Price = {txt2} and Current % = {txt3}")
def step_impl(context,txt1,txt2,txt3):
    print("Target % = ",txt1," and unit Price = ",txt2,"and Current % = ",txt3)
    context.xyz = [txt1,txt2,txt3]
    print(context.xyz)


@when("Current % {txt} Target %")
def step_impl(context,txt):
    if txt == "=":
      if context.xyz[0] == context.xyz[2]:
          print("Current % = Target %")
    elif txt == "<":
      if int(context.xy[0]) < int(context.xy[2]):
          print("Current % < Target %")
    else:
        if int(context.xy[0]) > int(context.xy[2]):
            print("Current % > Target %")

