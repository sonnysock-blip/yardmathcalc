"""Calculators added in the November 2026 update. Format: SPEC.md."""

TOOLS = [
 dict(
  slug="paver-count-calculator",
  kind="pavercount",
  group="Stone & hardscape",
  name="Paver Count Calculator",
  short="Pavers and polymeric sand bags for a patio.",
  title="Paver Count Calculator with Polymeric Sand",
  desc="Free paver calculator. Enter your patio size and paver size to get the number of pavers, pallets and 50 lb bags of polymeric sand, plus an optional cost estimate.",
  h1="Paver count calculator",
  lede="Enter the patio size and the paver size to see how many pavers to buy and about how many bags of polymeric sand it takes to fill the joints.",
  area=True,
  waste=10,
  fields=[
    dict(id="pl", label="Paver length", unit="in", value=8, step=0.25, hint="Actual size, not the catalog name. A 4x8 paver is 4 in by 8 in"),
    dict(id="pw", label="Paver width", unit="in", value=4, step=0.25),
    dict(id="joint", label="Joint width", unit="in", value=0.125, step=0.0625, hint="Often 1/16 to 1/8 in for tight-fit pavers; use your paver's spacing"),
    dict(id="cov", label="Sand coverage per 50 lb bag", unit="sq ft", value=90, step=5, hint="Check the bag. One manufacturer lists 60 to 120 sq ft for narrow joints"),
    dict(id="price", label="Price per paver", unit="$", optional=True),
  ],
  js="""(v,h)=>{ const cell=(v.pl+v.joint)*(v.pw+v.joint)/144;
      const n=cell>0?v.area/cell:0, bags=v.cov>0?v.area/v.cov:0;
      const rows=[["Area with extra",h.f(v.area,0)+" sq ft"],["Pavers per square foot",cell>0?h.f(1/cell,2):"0"],["Polymeric sand, 50 lb bags",h.c(bags)]];
      if(v.price>0) rows.push(["Estimated paver cost","$"+h.f(h.c(n)*v.price,2)]);
      return {big:[h.c(n),"pavers"], rows:rows, note:"Sand is figured on the same area as the pavers, so it runs slightly high. Bag coverage depends on joint width and depth, so use the figure on your bag."}; }""",
  table_head=["Paver size (in)","Pavers per sq ft (about)","Pavers per 100 sq ft"],
  table=[["4 x 8","4.5","450"],["6 x 6","4.0","400"],["6 x 9","2.7","270"],["12 x 12","1.0","100"],["16 x 16","0.56","56"]],
  table_title="Pavers per square foot by size",
  how="""<p>The count divides the patio area by the area one paver covers, including its share of the joint. A manufacturer lists 4.50 pavers per square foot for a 4 by 8 inch straight-edge paver, which matches the 4.5 figure from this method with very tight joints.</p>
<p><b>Area per paver</b> = (length + joint) x (width + joint) / 144<br><b>Pavers</b> = area with extra / area per paver<br><b>Sand bags</b> = area / coverage per bag</p>
<p>Example: a 12 ft by 10 ft patio is 120 sq ft. With 10% extra the area is 132 sq ft. A 4 by 8 inch paver with a 1/8 inch joint covers (8.125 x 4.125) / 144 = 0.233 sq ft, so you need about 567 pavers. Sand at 90 sq ft per 50 lb bag is 1.5, so buy 2 bags.</p>
<p>The extra percentage covers cut pavers along edges and breakage. Use 10% for straight patterns and 15% or more for herringbone or curves. Pavers sold on pallets are usually priced per square foot, so confirm the pallet coverage with your supplier.</p>""",
  faq=[("How many pavers do I need per square foot?","It depends on size. A 4 by 8 inch paver takes about 4.5 per square foot, a 6 by 9 takes about 2.7 and a 12 by 12 takes 1."),
       ("How much polymeric sand do I need?","One manufacturer's data sheet lists 60 to 120 sq ft per 50 lb bag with narrow joints and 25 to 40 sq ft with wide joints. Narrow joints on small pavers use the most sand per square foot, so check the coverage printed on your bag."),
       ("How much extra should I order?","About 10% for a simple layout, more for diagonal, herringbone or curved designs, since each cut piece wastes part of a paver."),
       ("Do I need a base under pavers?","Yes. Pavers sit on compacted gravel and a thin sand bed. Use the paver base calculator for the gravel and sand volumes.")],
  supplies=["pavers","polymeric sand","paver edge restraint","plate compactor rental"],
  related=["paver-base-calculator","gravel-calculator","retaining-wall-block-calculator"],
 ),

 dict(
  slug="landscape-fabric-calculator",
  kind="lfabric",
  group="Lawn & garden",
  name="Landscape Fabric Calculator",
  short="Rolls of weed barrier fabric and staples.",
  title="Landscape Fabric Calculator: Rolls and Staples",
  desc="Free landscape fabric calculator. Enter bed size, roll size and overlap to see how many rolls of weed barrier and how many staples you need to cover the area.",
  h1="Landscape fabric calculator",
  lede="Enter the area, roll size and seam overlap to see how many rolls of landscape fabric to buy and about how many staples to hold them down.",
  area=True,
  waste=10,
  fields=[
    dict(id="rw", label="Roll width", unit="ft", value=3, step=0.5, hint="Common widths are 3, 4 and 6 ft"),
    dict(id="rl", label="Roll length", unit="ft", value=50, step=10, hint="Common lengths are 50, 100 and 200 ft"),
    dict(id="ov", label="Seam overlap", unit="in", value=6, step=1, hint="Overlap neighboring strips by at least a few inches"),
    dict(id="sp", label="Staple spacing", unit="ft", value=3, step=0.5, hint="Along edges and seams; a retailer answer suggests 2 to 3 ft"),
    dict(id="price", label="Price per roll", unit="$", optional=True),
  ],
  js="""(v,h)=>{ const eff=v.rw-v.ov/12; const roll=v.rw*v.rl;
      const useful=eff>0&&v.rw>0?v.rl*eff:0;
      const rolls=useful>0?v.area/useful:0;
      const seamFt=eff>0?(v.area/eff):0;
      const staples=v.sp>0?(seamFt*2/v.sp):0;
      const rows=[["Area with extra",h.f(v.area,0)+" sq ft"],["One roll covers about",h.f(useful,0)+" sq ft after overlap"],["Rolls (rounded up)",h.c(rolls)],["Staples, rough count",h.c(staples)]];
      if(v.price>0) rows.push(["Estimated cost","$"+h.f(h.c(rolls)*v.price,2)]);
      return {big:[h.c(rolls),"rolls"], rows:rows, note:"Staples are a rough estimate for pinning both edges of each strip. Add more on slopes."}; }""",
  table_head=["Roll size","Area on the label","Covers after 6 in overlap (about)"],
  table=[["3 ft x 50 ft","150 sq ft","125 sq ft"],["4 ft x 100 ft","400 sq ft","350 sq ft"],["4 ft x 200 ft","800 sq ft","700 sq ft"],["6 ft x 100 ft","600 sq ft","550 sq ft"]],
  table_title="Roll coverage after overlap",
  how="""<p>Each strip is laid next to the last with an overlap, so a roll covers less than its label area. Rolls are sold in sizes like 4 ft by 100 ft and 4 ft by 200 ft.</p>
<p><b>Effective width</b> = roll width - overlap (ft)<br><b>Usable area per roll</b> = effective width x roll length<br><b>Rolls</b> = area with extra / usable area</p>
<p>Example: a 400 sq ft bed with 10% extra is 440 sq ft. A 3 ft by 50 ft roll with a 6 inch overlap has an effective width of 2.5 ft, so it covers 125 sq ft. You need 440 / 125 = 3.5, so buy 4 rolls.</p>
<p>Fabric is meant to be covered. One 4 by 200 ft roll listing recommends covering it with mulch, pine straw, soil or small rocks, and a retailer notes continuous sun exposure makes it brittle. The overlap and staple spacing here are adjustable because brands differ, so follow the instructions on your roll when they differ.</p>""",
  faq=[("How much overlap should landscape fabric have?","Check the package, since brands differ. This calculator defaults to 6 inches, and you can change it above."),
       ("How many rolls of landscape fabric do I need?","Divide your area, plus about 10% extra, by what one roll covers after overlap. The calculator does this for any roll size."),
       ("Does landscape fabric need to be covered?","Yes. Sun exposure breaks fabric down, so cover it with mulch, stone or soil."),
       ("How many staples do I need?","Space them every 2 to 3 feet along edges and seams as a starting point. A 4 by 200 ft roll retailer answer cites 100 to 200 pins per roll.")],
  supplies=["landscape fabric","landscape staples","garden knife","mulch"],
  related=["mulch-calculator","river-rock-calculator","gravel-calculator","bags-to-yards-calculator"],
 ),

 dict(
  slug="landscape-edging-calculator",
  kind="ledging",
  group="Lawn & garden",
  name="Landscape Edging Calculator",
  short="Feet of edging, sections and stakes for a bed.",
  title="Landscape Edging Calculator: Sections and Stakes",
  desc="Free landscape edging calculator. Enter bed length or outline, section length and stake spacing to see how many edging pieces and stakes to buy, plus cost.",
  h1="Landscape edging calculator",
  lede="Enter the total length of edging, the length of each piece and how far apart you place stakes to get a shopping count.",
  area=False,
  fields=[
    dict(id="len", label="Total edging length", unit="ft", value=60, step=1, hint="Measure the outline with a hose or string, then measure that"),
    dict(id="seg", label="Length of each piece", unit="ft", value=10, step=0.5, hint="Rolls and sections are often 8, 10 or 20 ft"),
    dict(id="stk", label="Stake spacing", unit="ft", value=3, step=0.5, hint="Use the spacing in the product instructions"),
    dict(id="extra", label="Extra for cuts and corners", unit="%", value=5, step=1),
    dict(id="price", label="Price per piece", unit="$", optional=True),
  ],
  js="""(v,h)=>{ const L=v.len*(1+v.extra/100);
      const pcs=v.seg>0?L/v.seg:0, stakes=v.stk>0?L/v.stk+1:0;
      const rows=[["Length with extra",h.f(L,1)+" ft"],["Pieces (rounded up)",h.c(pcs)],["Stakes, rough count",h.c(stakes)]];
      if(v.price>0) rows.push(["Estimated cost","$"+h.f(h.c(pcs)*v.price,2)]);
      return {big:[h.c(pcs),"pieces"], rows:rows, note:"Stakes may come with the edging. Curves may need extra stakes."}; }""",
  table_head=["Bed shape","Edging length"],
  table=[["Square bed, side S","4 x S"],["Rectangle, L by W","2 x (L + W)"],["Circle, diameter D","3.14 x D"],["Half circle, diameter D","about 2.57 x D (curve plus the straight side)"]],
  table_title="Edging length by shape",
  how="""<p>Edging is bought by length, so measure the outline of the bed, add a little for cuts and divide by the length of each piece.</p>
<p><b>Length with extra</b> = length x (1 + extra %)<br><b>Pieces</b> = length with extra / piece length, rounded up<br><b>Stakes</b> = length with extra / stake spacing + 1</p>
<p>Example: a bed that is 20 ft by 10 ft has a perimeter of 2 x (20 + 10) = 60 ft. With 5% extra that is 63 ft. Using 10 ft sections, you need 7 pieces. Stakes every 3 ft come to 63 / 3 + 1 = 22.</p>
<p>If one side runs along a wall, fence or lawn you do not edge, leave that side out. For a curved bed, lay a garden hose in the shape you want, then measure the hose. Spacing and piece length differ by product, so enter the numbers printed on yours.</p>""",
  faq=[("How do I measure edging for a curved bed?","Lay a hose or rope along the curve, straighten it and measure it."),
       ("How much extra edging should I buy?","About 5% covers cuts and mistakes. Complex shapes may need 10%."),
       ("How far apart should edging stakes be?","Follow the instructions for your product. This calculator defaults to 3 ft and you can change it."),
       ("Do I add edging around the whole bed?","Only along sides that meet lawn or paths. Skip sides against walls or fences.")],
  supplies=["landscape edging","edging stakes","edging spade","rubber mallet"],
  related=["mulch-calculator","landscape-fabric-calculator","river-rock-calculator","topsoil-calculator"],
 ),
]
