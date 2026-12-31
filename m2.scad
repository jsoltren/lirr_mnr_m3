// New Haven Line M2 "Cosmopolitan" (GE / Budd / Canadian Vickers / Avco, 1972-77), Penn Central, Conrail and Metro-North.
// Parametric HO model for 3D printing, made for a 0.4 mm nozzle.
//
// The M2 has the M3's body, doors, windows and trucks. So this file takes m3.scad and replaces only what is different.
// Units, axes and confidence marks are as explained there. See RESEARCH.md, "The M2".
//
// Three cars. A pair is an even car and an odd one, coupled blind end to blind end; a bar car takes the place of the odd one.
car  = "even";     // [even, odd, bar]  even: "A" car with the pantograph.  odd: "B" car with the lavatory.  bar: cafe car, odd number
include <m3.scad>
part = "assembly"; // [assembly, assembled, shell, interior_front, interior_rear_even, chassis_even, pantograph, headlight]

// ================= Shell =================
// Blank plates in the middle window group, both sides, over the air housings. The bar car has no middle windows on the right: the bar is there [P]
function pane_kind(k,j,i) = j==2 && (i==1 || i==2) ? 2 : 0;
function side_has(k,j) = !(car=="bar" && k>0 && j>=1 && j<=3);
function rail_x(d,k) = k<0 ? d-door_w/2-4.5 : d+door_w/2+4.5;                                       // at the left of each door as you face it [P]
module markers_2d() for (z=[122,128]) translate([s(77),s(z)]) circle(d=.9);                         // [d]
vents_x = [76,976];                                                                                 // [d][P]
// Delivered without a headlight over the door. It came later, and is a part of its own: glue it on, or leave it off
module headlight_mount_2d() {}
module headlight() {}
module headlight_cuts() {}

// The long housing on the roof, for the resistor grids. z, half width. The ends slope and have mesh in them [d]; the width is from photos [P]
hump_s = [[146,46],[150,45],[168,41.5],[173,38.5],[176,31],[177,20]];
function hump_x(z) = 176 + 42*max(0, min(26, z-150))/26;                                            // [d]
hump_l = 1013;                                                                                      // sum of the x of both ends
module hump(g=0) hull() polyhedron([for (l=hump_s, m=[0,1], k=[-1,1]) let(x=hump_x(l[0])*s(1)-1.2*g)
    [m==0 ? x : s(hump_l)-x, k*(s(l[1])+g), s(l[0])+(l[0]>170 ? g : 0)]], [[for (i=[0:4*len(hump_s)-1]) i]]);
module grid_house() difference() {
  union() {
    hump();
    intersection() { hump(.25); for (i=[-9:9]) translate([s(221),i*1.2-line/2,s(170)]) cube([s(hump_l-442),line,20]); }
  }
  for (k=[-1,1]) side(k) difference() {                    // louvers
    inch([272,742], [30,60], [152.5,169]);
    hump(-.4);
    for (z=[155.3:3.2:168]) inch([260,750], [20,70], [z,z+line/s(1)]);
  }
  for (m=[0,1]) translate([m==0 ? 0 : s(hump_l),0,0]) scale([m==0 ? 1 : -1,1,1]) difference() {     // mesh in the ends, in five panels
    inch([170,214], [-35.5,35.5], [153.5,171.5]);
    hump(-.4);
    for (y=[-21.3,-7.1,7.1,21.3]) inch([170,230], [y-1.1,y+1.1], [150,180]);
  }
}
pan_x = [839,988];  pan_y = 24;  z_pad = 158;              // deck of the pantograph [d]
pins  = [846,981];                                         // two pins on the pad go into holes in the deck
module on_roof() {
  grid_house();
  intersection() { body(.9); both_sides() rbox(505, 511, 135.2, 138.6, .8); }                       // door indicator light, red
  if (car=="even") {
    inch(pan_x, [-pan_y+2,pan_y-2], [150,z_pad]);
    for (x=pins) translate([s(x),0,s(z_pad)-1]) cylinder(d=1.6, h=1.7);
  } else inch([867,893], [-14,14], [150,162]);             // low box on the odd car [d]
}

// ---- Pantograph, folded: a deck with its insulators, and a flat frame that goes on their pegs. Outline from the brochure, shapes from photos ----
ins_x = [854,910];  ins_y = 15;  z_ins = 172;              // insulators [d]
deck_t = .8;
module insulator() {
  h = s(z_ins-z_pad)-deck_t;
  cylinder(d=1.5, h=h);
  for (i=[0:2]) translate([0,0,h*(.04+.31*i)]) { cylinder(d1=1.5, d2=2.7, h=.5); translate([0,0,.5]) cylinder(d=2.7, h=.2); translate([0,0,.7]) cylinder(d1=2.7, d2=1.5, h=.3); }
  cylinder(d=1.0, h=h+.8);                                 // peg
}
module pan_deck() difference() {
  union() {
    inch(pan_x, [-pan_y,pan_y], [0,deck_t/s(1)]);
    for (k=[-1,1], i=[0:3]) translate([s(pan_x[0]),k*(s(pan_y)-.25-i*.9)-.23,0]) cube([s(pan_x[1]-pan_x[0]),.46,deck_t+.3]);         // walkway
    for (x=ins_x, k=[-1,1]) translate([s(x),k*s(ins_y),deck_t]) insulator();
    translate([0,0,deck_t-.01]) { inch([930,966], [-7,7], [0,7]); inch([866,898], [-5,5], [0,5]); }   // air cylinder, springs
  }
  for (x=pins) translate([s(x),0,-1]) cylinder(d=1.9, h=3);
}
module bar2d(a, b, w=1) hull() for (p=[a,b]) translate(p*s(1)) circle(d=w, $fn=24);
module pan_frame() difference() {
  union() {
    linear_extrude(1.1) {
      for (k=[-1,1]) scale([1,k]) {
        bar2d([ins_x[0],ins_y], [ins_x[1],ins_y]);  bar2d([ins_x[1],ins_y], [935,8]);                // base frame
        bar2d([935,8], [971,4], 1.2);                      // lower arm, to the knee
        bar2d([971,4], [863,24]);                          // upper arm, wider toward the head
        for (x=ins_x) translate([s(x),s(ins_y)]) circle(d=2.6);
      }
      for (x=ins_x) bar2d([x,-ins_y], [x,ins_y]);
      bar2d([971,-5], [971,5], 1.8);  bar2d([935,-8], [935,8]);
    }
    linear_extrude(1.6) for (k=[-1,1]) scale([1,k]) {      // head: two strips, with horns
      for (x=[857.5,868]) { bar2d([x,0], [x,28]); bar2d([x,28], [862.7,39]); }
      bar2d([857.5,24], [868,24]);
    }
  }
  for (x=ins_x, k=[-1,1]) translate([s(x),k*s(ins_y),-1]) cylinder(d=1.25, h=4);
}
module pantograph() { translate([-s(pan_x[0]),0,0]) pan_deck();  translate([-s(pan_x[0])+2,21,0]) pan_frame(); }

// ---- Headlight: a round lamp on a curved foot over the storm door [P] ----
z_lamp = 147.5;  x_lens = -2.4;  foot_t = 2.2;
module lamp_part() difference() {
  union() {
    translate([s(x_lens),0,s(z_lamp)]) rotate([0,90,0]) { cylinder(d=s(10.8), h=s(5)); translate([0,0,s(5)-.01]) cylinder(d1=s(10.8), d2=s(7), h=s(17)); }
    difference() {                                         // flat in front, to print lens down without supports; the back takes the curve of the cab
      translate([s(x_lens),0,s(z_sill)]) rotate([90,0,90]) linear_extrude(foot_t) polygon([[-15.5,95.5],[15.5,95.5],[15.5,98],[7,106],[-7,106],[-15.5,98]]*s(1));
      translate([s(x_lens)-1,0,s(z_lamp)]) rotate([0,90,0]) difference() { cylinder(d=s(10.8)+1, h=1.3); cylinder(d=s(10.8), h=4, center=true); }        // a groove sets off the lamp
    }
  }
  body(.03);
  translate([s(x_lens)-1,0,s(z_lamp)]) rotate([0,90,0]) cylinder(d=s(8), h=1.4);
}
module headlights() for (i=[0:2]) translate([i*9,0,-s(x_lens)]) rotate([0,-90,0]) translate([0,0,-s(z_lamp)]) lamp_part();     // one, and two spare
module extras(push=.05) {                                  // push: into the shell, so that the assembled car is one solid
  translate([push,0,-push]) lamp_part();
  if (car=="even") { translate([0,0,s(z_pad)-push]) pan_deck();  translate([0,0,s(z_ins)-push-.02]) pan_frame(); }
}

// ================= Chassis =================
// Trucks and pilot are the M3's. The equipment: transformer, rectifiers and more [d][P]. Boxes keep clear of the four shell screws in the doorways.
// As in the brochure, which draws the left side of the odd car and the right side of the even one as mirror images; 8744 agrees
module first_box(k) { ebox(k, [225,234], [27,49], 17);  ebox(k, [226.5,232.5], [48,50.4], 19, 37.5);  ebox(k, [230,251], [14,30], 18); }      // clear of the wheels in curves
module gear_drawn(k) {
  first_box(k);
  ladder(k, [264,279]);
  cabinet(k, [283,347], 15, n=2, latch=3);
  drum(k);  ebox(k, [345,366], [28,38], 34);
  ladder(k, [407,430]);  ebox(k, [405,432], [18,42], 18);
  ebox(k, [437,509], [18,46], 13);  ebox(k, [446,506], [20,42], 10.5);                              // transformer, with ribs
  for (x=[439:7.5:504]) ebox(k, [x,x+2.4], [45,48.8], 15, 38);
  side(k) { hull() { inch([505,512], [26,42], [22,38]); inch([543,549], [26,42], [16,z_cbi+.5]); }                      // blower duct
    translate([s(546),0,s(24)]) rotate([-90,0,0]) cylinder(d=s(20), h=s(46)); inch([538,554], [20,46], [24,z_cbi+.5]); }
  cabinet(k, [557,641], 17, n=2);  ebox(k, [608,641], [18,44], 10.5);
  cabinet(k, [653,755], 16, n=2, latch=2);
  ladder(k, [786,801]);
}
// Left side of the even car, from a photo of an "844-" car in 2006: camera solved in plan, equipment 12 in behind the side
module gear_even_left(k) {
  ladder(k, [216,233]);                                    // 7 in ahead of its place: a shell screw is there
  cabinet(k, [256,318], 16);
  ebox(k, [321,473], [18,49], 16);
  for (x=[[323,352],[356,404],[408,471]]) ebox(k, x, [48,50.4], 18, 37.5);
  ebox(k, [337,341], [49,51.6], 30, 33);
  ebox(k, [477,497], [28,47], 22);  ebox(k, [501,534], [28,48], 21);
  ebox(k, [545,566], [22,45], 19);
  ebox(k, [567,755], [18,49], 16);
  for (x=[[569,671],[675,753]]) ebox(k, x, [48,50.4], 18, 37.5);
  ladder(k, [786,801]);
}
// Right side of the odd car: the front as on 8707 at Danbury; behind the drum a guess, after the other sides
module gear_odd_right(k) {
  first_box(k);
  ladder(k, [264,279]);
  for (x=[291,304]) side(k) { translate([s(x),s(43),s(17)]) { cylinder(d1=s(6), d2=s(9.5), h=s(3)); translate([0,0,s(3)-.01]) cylinder(d=s(9.5), h=z_cb-s(20)+.2); } }  // air tanks or filters
  ebox(k, [312,346], [18,44], 20);
  drum(k);
  cabinet(k, [400,520], 16, n=2, latch=3);
  ebox(k, [530,547], [28,46], 22);
  cabinet(k, [557,641], 17, n=2);
  cabinet(k, [653,755], 16, n=2, latch=2);
  ladder(k, [786,801]);
}
module drum(k) side(k) {
  translate([s(377),0,s(26.5)]) rotate([-90,0,0]) { cylinder(d=s(28), h=s(45)); cylinder(d=s(20), h=s(47.5)); cylinder(d=s(7), h=s(49.5)); }
  inch([363,391], [8,45], [26.5,z_cbi+.5]);
}
module equipment(odd=false) {
  if (car=="even") { gear_even_left(-1); gear_drawn(1); }
  else { gear_drawn(-1); gear_odd_right(1); }
}

// ================= Interior =================
// Coaches: the brochure's plan. The odd car's seats are the M3's odd ones mirrored: there the lavatory is on the left, here as in the brochure
house_x = [476,540];                                       // air housings, both sides: no window seats there [d]
function short(k,i) = i==5 || i==6 ? 1 : 0;
module house(k, depth=16.6) at_floor() side(k) linear_extrude(60) translate([s((house_x[0]+house_x[1])/2),yw]) offset(.8) offset(-.8) square([s(house_x[1]-house_x[0]),2*s(depth)], center=true);
module coach(lav) {
  if (lav) scale([1,-1,1]) seats(true); else seats();
  for (k=[-1,1]) house(k);
  cab();
}
module furniture(lav=false) if (car=="bar") cafe(); else coach(car=="odd");

// ---- Bar car, from photos of 8657 and of the last day in 2014, and the Penn Central Post of March 1974: a 30 ft bar and a lounge at each end ----
rack_x = car=="bar" ? [[52,179.5], [832.5,1000]] : [[52,179.5], [309.5,702.5], [832.5,1000]];        // no racks over the bar
// The model is 18 in narrower inside than the car: bar, aisle and counters are all a little narrower for that
bar_x  = [352,658];  bar_y = 6;  bar_h = 42;               // the bar: ends, front, height                 [P], ends to about 10 in
yb     = 50.6;                                             // just past the edge of the tray
clos_x = 962;  clos_y = 21;                                // lockers at the blind end                     [P]
sofa   = [[0,0],[0,38],[-4,38],[-6.5,20],[-21,19],[-22.5,17.5],[-22.5,14],[-18,9],[-18,0]];
module sofa_side(k, x) at_floor(x[0]) side(k) translate([0,yw,0]) rotate([90,0,90]) linear_extrude(s(x[1]-x[0])) polygon(sofa*s(1));
module sofa_end(k, x, dir, y) at_floor(x) side(k) translate([0,s(y),0]) scale([dir,1,1]) rotate([90,0,0]) scale([-1,1,-1]) linear_extrude(yw-s(y)) polygon(sofa*s(1));
module pole(x, y, table=false) at_floor(x) translate([0,s(y),0]) {
  cylinder(d=1.5, h=40, $fn=32);
  if (table) { translate([0,0,s(42)-1.5]) cylinder(d1=1.5, d2=4.4, h=1.45, $fn=48); translate([0,0,s(42)-.05]) cylinder(d=4.4, h=.5, $fn=48); }
}
module screen(x, k) difference() {                         // beside a door: wood below, glass above, left open here
  union() { partition(x, k); at_floor(x) side(k) translate([-part_t/2-.2,yw-s(36),s(39)]) cube([part_t+.4,s(36),.8]); }
  at_floor(x) side(k) translate([-2,yw-s(32.5),s(42)]) cube([4,s(28),s(31)]);
}
module counter(x, y, h) at_floor() {                       // with a rounded edge
  inch(x, y, [0,h-3]);
  translate([0,0,s(h-3)-.6]) hull() { inch(x, y, [0,.1]); translate([0,0,.6]) inch([x[0]-1.5,x[1]+1.5], [y[0]-1.5,y[1]], [0,3]); }
}
module cafe() {
  cab();
  for (k=[-1,1]) {
    sofa_side(k, [49,213]);  sofa_end(k, 49, 1, clos_y);                                            // cab end lounge
    sofa_side(k, [799,clos_x]);  sofa_end(k, clos_x, -1, clos_y);                                   // blind end lounge
    for (d=doors, dir=[-1,1]) screen(d+dir*28.8, k);
    at_floor() side(k) {                                   // lockers
      translate([s(clos_x),s(clos_y),0]) cube([part_t,yw-s(clos_y),40]);
      difference() {
        translate([s(clos_x),s(clos_y),0]) cube([s(Lb-clos_x),part_t,40]);
        for (x=[clos_x+7,clos_x+33]) translate([s(x),s(clos_y)-1,-1]) cube([line,1.3,s(77)]);
      }
    }
  }
  for (p=[[100,10],[150,-10],[872,10],[915,-10]]) pole(p[0], p[1], true);
  for (x=[318,700]) pole(x, -14);
  // the bar, on the right: counter with both ends turned back to the wall, shelves behind it between two columns
  counter(bar_x, [bar_y,bar_y+19], bar_h);
  for (x=[[bar_x[0],bar_x[0]+20], [bar_x[1]-20,bar_x[1]]]) at_floor() inch(x, [bar_y,yb], [0,bar_h]);
  at_floor() {
    for (x=[[bar_x[0]+8,bar_x[0]+36], [bar_x[1]-36,bar_x[1]-8]]) inch(x, [31,yb], [0,90]);         // columns
    inch([bar_x[0]+30,bar_x[1]-30], [47,yb], [0,90]);                                              // wall behind the bar
    inch([bar_x[0]+30,bar_x[1]-30], [39,yb], [0,34]);
    for (x=[[392,470],[540,618]], z=[44,54,64]) hull() { inch(x, [41,48], [z+1,z+2.5]); inch(x, [47,48], [z-6,z+2.5]); }
    difference() {                                         // slanted picture between the shelves
      hull() { inch([474,536], [40.5,48], [34,36]); inch([474,536], [45,48], [82,84]); }
      hull() { inch([477,533], [30,41.8], [39,40]); inch([477,533], [30,45], [79,80]); }
    }
  }
  // counters along the walls and beside the doors
  for (x=[[275,bar_x[0]+1], [bar_x[1]-1,737]]) counter(x, [39,yb], bar_h);
  for (x=[[274,287], [725,738]], k=[-1,1]) side(k) counter(x, [16,yb], k<0 ? 38 : bar_h);
  for (x=[[275,478], [538,737]]) side(-1) difference() {
    counter(x, [38,yb], 38);
    at_floor() for (a=[x[0]+30:26:x[1]-25]) inch([a,a+16], [30,40], [25,32]);                      // openings for waste
  }
  house(-1, 17.5);
}
if (part=="pantograph") pantograph();
else if (part=="headlight") headlights();
else if (part=="check_extras") intersection() { the_shell(); extras(push); }
push = -.01;
