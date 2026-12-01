"""Calculators added in the December 2026 update. Format: SPEC.md."""

TOOLS = [
 dict(
  slug="rain-garden-size-calculator",
  kind="raingarden",
  group="Lawn & garden",
  name="Rain Garden Size Calculator",
  short="Rain garden area from roof size and soil.",
  title="Rain Garden Size Calculator: Area and Soil Volume",
  desc="Free rain garden size calculator. Enter the roof or paved area that drains to the garden, your soil type and depth to get the garden area and excavation volume.",
  h1="Rain garden size calculator",
  lede="Enter the area that drains into the garden, your soil type and how deep the garden will be. The calculator gives the garden area using a published extension sizing table.",
  area=False,
  fields=[
    dict(id="drain", label="Drainage area", unit="sq ft", value=1000, step=50, hint="Roof footprint that feeds the downspout, plus any patio or lawn that drains to the same spot"),
    dict(id="soil", label="Soil type", type="select", value=1, options=[[0,"Sandy"],[1,"Silty"],[2,"Clayey"]]),
    dict(id="loc", label="Depth and location", type="select", value=0, options=[[0,"3 to 5 in deep, within 30 ft of the downspout"],[1,"6 to 7 in deep, within 30 ft of the downspout"],[2,"8 in deep, within 30 ft of the downspout"],[3,"Any depth, more than 30 ft from the downspout"]]),
    dict(id="depth", label="Digging depth", unit="in", value=4, step=0.5, hint="Used only for the soil volume. Match the depth you picked above"),
  ],
  js="""(v,h)=>{ const T=[[0.19,0.15,0.08,0.03],[0.34,0.25,0.16,0.06],[0.43,0.32,0.20,0.10]];
      const row=T[Math.min(2,Math.max(0,Math.round(v.soil)))]||T[1]; const fac=row[Math.min(3,Math.max(0,Math.round(v.loc)))]||0;
      const a=v.drain*fac, yd=a*v.depth/12/27;
      const rows=[["Size factor",h.f(fac,2)+" of drainage area"],["Soil to dig out",h.f(yd,1)+" cu yd"],["Smaller garden that still handles about 90% of runoff",h.f(a*0.7,0)+" sq ft"]];
      if(a>300) rows.push(["Note","Over 300 sq ft: split into smaller gardens"]);
      return {big:[h.f(a,0),"sq ft of rain garden"], rows:rows, note:"Based on the University of Nebraska NebGuide G1758 sizing table. Keep the garden at least 10 ft from the house and make it about twice as long as it is wide."}; }""",
  table_head=["Soil","3-5 in deep","6-7 in deep","8 in deep","More than 30 ft away"],
  table=[["Sandy","0.19","0.15","0.08","0.03"],["Silty","0.34","0.25","0.16","0.06"],["Clayey","0.43","0.32","0.20","0.10"]],
  table_title="Size factors (garden area as a share of drainage area)",
  how="""<p>The garden area is the drainage area times a size factor. The factor falls as the garden gets deeper and as the soil drains faster. These factors come from University of Nebraska Extension guide G1758.</p>
<p><b>Garden area</b> = drainage area x size factor<br><b>Soil to dig</b> = garden area x depth (ft) / 27</p>
<p>Example: a roof section of 1,000 sq ft drains to a garden on silty soil, within 30 ft of the downspout and 4 in deep. The factor is 0.34, so the garden is 340 sq ft. That is over 300 sq ft, so the guide advises splitting it into smaller gardens, for example two of 170 sq ft. Digging 4 in over 340 sq ft moves about 4.2 cu yd.</p>
<p>The guide says a typical home garden runs 100 to 300 sq ft, that cutting the size by up to 30% still handles about 90% of average runoff, and that the garden should drain within 24 to 48 hours. Depth should follow the slope of the site: 3 to 5 in under 4% slope, 6 to 7 in for 5 to 7%, and 8 in for 8 to 12%. Pick another site if the slope is over 12%.</p>""",
  faq=[("How big should a rain garden be?","Multiply the drainage area by a size factor from 0.03 to 0.43, depending on soil, depth and distance from the downspout. A typical home rain garden is 100 to 300 sq ft."),
       ("How deep should a rain garden be?","Extension guidance is 4 to 8 inches and no deeper than 8, since deeper gardens drain too slowly. Flatter sites get shallower gardens."),
       ("How far from the house should it be?","At least 10 feet from the foundation so water does not drain back toward the house. Also keep it away from septic systems and wells."),
       ("Can I put a rain garden in clay soil?","Yes, but clay needs a larger garden, about 0.43 of the drainage area at 3 to 5 inches deep. The soil should still absorb at least 0.25 inch per hour.")],
  supplies=["native rain garden plants","garden shovel","hardwood mulch","downspout extension"],
  related=["topsoil-calculator","mulch-calculator","compost-calculator","river-rock-calculator"],
 ),

 dict(
  slug="artificial-turf-infill-calculator",
  kind="turfinfill",
  group="Lawn & garden",
  name="Artificial Turf Infill Calculator",
  short="Turf length and infill bags for a lawn.",
  title="Artificial Turf Infill Calculator: Turf and Sand Bags",
  desc="Free artificial turf infill calculator. Enter lawn size, roll width and infill rate to get linear feet of turf, pounds of infill and the number of bags to buy.",
  h1="Artificial turf infill calculator",
  lede="Enter the lawn area and the infill rate for your turf to see how many pounds and bags of infill to buy, and how many feet to cut from a roll.",
  area=True,
  waste=5,
  fields=[
    dict(id="rw", label="Roll width", unit="ft", value=12, step=1, hint="One turf maker lists rolls 6 to 13 ft wide. Use your product's width"),
    dict(id="rate", label="Infill rate", unit="lb/sq ft", value=2.5, step=0.25, hint="Silica sand rule of thumb is 2 to 3 lb for 1 to 2 in pile. Use your turf maker's number if given"),
    dict(id="bag", label="Infill bag size", unit="lb", value=50, step=5, hint="50 lb is common for sand and many infills; some products come in 25 lb bags"),
    dict(id="price", label="Price per bag of infill", unit="$", optional=True),
  ],
  js="""(v,h)=>{ const lin=v.rw>0?v.area/v.rw:0, lb=v.area*v.rate, bags=v.bag>0?lb/v.bag:0;
      const rows=[["Area with extra",h.f(v.area,0)+" sq ft"],["Turf to cut",h.f(lin,1)+" linear ft at "+h.f(v.rw,0)+" ft wide"],["Infill",h.c(lb)+" lb"]];
      if(v.price>0) rows.push(["Estimated infill cost","$"+h.f(h.c(bags)*v.price,2)]);
      return {big:[h.c(bags),"bags of infill"], rows:rows, note:"Infill is figured on the area with extra, so it runs slightly high. Rates vary by pile height and product, so follow your turf's instructions."}; }""",
  table_head=["Use and pile height","Infill rate (lb per sq ft, about)"],
  table=[["Pet or playground, 1 to 1-1/4 in pile","1.5 to 2.5"],["Landscape, 1-1/2 to 1-3/4 in pile","2.5 to 3.5"],["Landscape, 1-7/8 to 2-1/4 in pile","3.5 to 4.5"],["Putting green top dressing","0.25 to 0.5"]],
  table_title="Infill rates for one manufacturer's engineered infill",
  how="""<p>Infill weight is the turf area times a pounds-per-square-foot rate that depends on the pile height and the infill material. Turf length is the area divided by the roll width.</p>
<p><b>Turf length</b> = area with extra / roll width<br><b>Infill (lb)</b> = area with extra x rate<br><b>Bags</b> = infill / bag size, rounded up</p>
<p>Example: a 300 sq ft lawn with 5% extra is 315 sq ft. On 12 ft wide turf that is 26.3 linear ft. At 2.5 lb per sq ft the infill is 788 lb, or 16 bags of 50 lb.</p>
<p>The table lists rates from one infill maker's guide for its own engineered infill, and the same guide gives a general rule of about 2 to 3 lb of silica sand per sq ft for 1 to 2 in pile. Rates differ by product, so treat these as starting points and check what your turf's maker recommends. Infill settles over time, so check depth once a year.</p>""",
  faq=[("How much infill do I need per square foot?","About 2 to 3 pounds of silica sand per square foot for turf with a 1 to 2 inch pile, according to one infill maker. Other infills use different rates, so check your turf's instructions."),
       ("How many bags of infill do I need?","Multiply the area by the rate and divide by the bag size. Sand and many infills come in 50 lb bags, though some come in 25 lb bags."),
       ("How wide are artificial turf rolls?","One turf maker lists rolls between 6 and 13 feet wide and 66 to 82 feet long. Widths differ by product."),
       ("Do I need infill for every turf?","Not always, since some turf is designed to be installed without it. Follow the manufacturer's instructions for your product.")],
  supplies=["artificial turf infill","silica sand","turf seam tape","power broom"],
  related=["sod-calculator","paver-base-calculator","gravel-calculator","landscape-edging-calculator"],
 ),

 dict(
  slug="flagstone-calculator",
  kind="flagstone",
  group="Stone & hardscape",
  name="Flagstone Calculator",
  short="Tons and pallets of flagstone for a patio.",
  title="Flagstone Calculator: Tons and Pallets Needed",
  desc="Free flagstone calculator. Enter patio or walkway size and the coverage per ton to get tons of flagstone, pallets and an estimated cost. Includes a waste allowance.",
  h1="Flagstone calculator",
  lede="Enter the area and the coverage per ton from your supplier to see how many tons of flagstone to order and about how many pallets that is.",
  area=True,
  waste=15,
  fields=[
    dict(id="cov", label="Coverage per ton", unit="sq ft", value=90, step=5, hint="Irregular flagstone about 1-1/2 in thick is often listed at 80 to 100 sq ft per ton. Ask your supplier"),
    dict(id="pal", label="Tons per pallet", unit="tons", value=1.75, step=0.25, hint="One supplier says irregular flagstone pallets average 1.5 to 2 tons"),
    dict(id="price", label="Price per ton", unit="$", optional=True),
  ],
  js="""(v,h)=>{ const tons=v.cov>0?v.area/v.cov:0, pal=v.pal>0?tons/v.pal:0;
      const rows=[["Area with extra",h.f(v.area,0)+" sq ft"],["Tons (exact)",h.f(tons,2)],["Pallets, about",h.f(pal,1)]];
      if(v.price>0) rows.push(["Estimated cost","$"+h.f(tons*v.price,2)]);
      return {big:[h.f(tons,1),"tons of flagstone"], rows:rows, note:"Coverage depends on thickness and cut, and suppliers list wide ranges. Ask for the figure for your exact stone."}; }""",
  table_head=["Product type","Thickness","Listed coverage per ton"],
  table=[["Full color bluestone, irregular","about 1-1/2 in","80 to 100 sq ft"],["Western stone, thin cuts","1 to 3 in","180 to 225 sq ft (thinner cut)"],["Western stone, thicker cuts","1 to 3 in","80 to 100 sq ft"],["Pattern bluestone","1-1/2 in (natural cleft 1-1/4 to 2 in)","Varies by product"]],
  table_title="Coverage figures listed by suppliers",
  how="""<p>Flagstone is sold by weight, so tons depend on how many square feet one ton covers. Thicker stone covers less per ton.</p>
<p><b>Tons</b> = area with extra / coverage per ton<br><b>Pallets</b> = tons / tons per pallet</p>
<p>Example: a 10 ft by 12 ft patio is 120 sq ft. Adding 15% for irregular cuts gives 138 sq ft. At 90 sq ft per ton you need 1.53 tons, which is under one pallet if your supplier's pallets average 1.75 tons.</p>
<p>One how-to source suggests adding 10 to 15 percent for waste. Coverage figures vary a lot by stone, with suppliers listing ranges such as 80 to 100 sq ft per ton for thick cuts and about 180 to 225 for thin ones, so get the number for your stone before you order. Stone laid on a sand base needs to be thick enough not to crack, and thinner stone is usually set on concrete.</p>""",
  faq=[("How many square feet does a ton of flagstone cover?","It depends on thickness. Suppliers list about 80 to 100 sq ft per ton for stone around 1-1/2 inches thick, and more for thin cuts."),
       ("How much extra flagstone should I order?","About 10 to 15 percent for cuts and breakage, and toward the high end for irregular shapes with wide joints."),
       ("How much does a pallet of flagstone weigh?","One supplier says irregular flagstone pallets average 1.5 to 2 tons. Other products may differ."),
       ("What goes under a flagstone patio?","A compacted gravel base and a sand or screenings bed is common. Use the paver base calculator for gravel and sand volumes, and follow your stone supplier's advice for depth.")],
  supplies=["flagstone","polymeric sand","masonry chisel","plate compactor rental"],
  related=["paver-base-calculator","paver-count-calculator","gravel-calculator","cubic-yards-to-tons-calculator"],
 ),
]
