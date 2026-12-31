// Long Island Rail Road M3 (Budd / Transit America, 1984-86).
// Parametric HO model for 3D printing, made for a 0.4 mm nozzle. Output is in millimetres.
//
// Prototype dimensions are in INCHES and pass through s().
// Mechanical things (walls, clearances, screws) are in real MILLIMETRES.
//
// Axes: X along the car (cab face at 0, blind end at 1002 in), Y across, Z up from top of rail.
// y>0 is the right side of the car, facing forward: the engineer's side.
// Both cars of a married pair are this same car, coupled blind end to blind end. Inside, the odd car has a lavatory at the
// blind end, and under the floor some of the equipment differs: the names of the parts say _even or _odd_lav.
//
// m2.scad includes this file and replaces what is different on the New Haven Line's M2: whatever is marked "m2.scad" below.

/* [What to render] */
part = "assembly"; // [assembly, assembled, shell, interior_front, interior_rear_even, interior_rear_odd_lav, interior_even, interior_odd_lav, chassis_even, chassis_odd_lav, truck, wheels, wheels_hollow, truck_metal, wheels_metal]

/* [Printing] */
scale_ratio = 87.1;
wall   = 1.3;    // shell thickness
clr    = 0.25;   // chassis-to-shell clearance, per side
line   = 0.45;   // narrowest raised or engraved line
relief = 0.35;   // height of raised trim
plate_angle = -45;   // the long parts lie diagonally on a 256 mm bed, clear of the front left corner

/* [Hardware] */
wheel_d     = 9.6;   // 33 in HO wheel tread, as on the R46; the real ones are 32 in
journal_d   = 3.6;   // what turns in the truck: 3.6 = the printed axle, and the spacer tube of the R46's wheels
clip_grip   = 0.32;  // truck: how much narrower than the axle the mouth of its bearings is. More holds the axle tighter; over .4 the clips may break
axle_fit    = 0.12;  // how much wider than the axle the recess in the back of a wheel is, where it grips. Holes print small, so this is a push fit
rod_d       = 1.75;  // filament axle of the R46's wheels
wheel_hole  = 1.8;   // wheels_hollow: hole through each wheel, as on the R46. The screw cuts into it
axle_bore   = 2.0;   // wheels_hollow: bore of the axle, as on the R46. It prints narrower, so an M2 self-tapping screw grips
hub_out     = -0.7;  // wheels_hollow: where the screw head sits, from the face of the wheel. 1.0 out on the R46; here it is sunk, to clear the brackets on the chassis in curves
metal_d     = 2.38;  // shaft of a bought HO wheelset between its wheels, for truck_metal: 3/32 in. Some have 2.0 mm: measure yours.
screw_l     = 6;     // all screws are M2 x 6 with a pan head 5 mm across
screw_pilot = 1.7;   // hole that the thread cuts into
screw_clear = 2.4;   // hole that it passes through
screw_head  = 5.7;   // room for the head

/* [Hidden] */
$fn = 64;
e = 0.01;
function s(in) = in * 25.4 / scale_ratio;
function s_in(mm) = mm * scale_ratio / 25.4;

// ---- Prototype dimensions (inches) ----
// [W] = published, [d] = scaled from the Budd M2 brochure drawing (same body), checked against
// M3 photos, [P] = measured from photographs, [S] = simplified for printing. See RESEARCH.md.
Lb      = 1002;    // cab face to blind end wall                    [d]
L_dia   = 8.7;     // diaphragm frame beyond the end wall            [d]
buf     = 4.5;     // buffer beam beyond the cab face                [d]
H       = 156;     // 13' 0" over the roof                           [W]
z_floor = 48;      // 4' 0"                                          [W]
z_sill  = 40;      // bottom of the skirt: really 38 at the cab, 41-42 along the sides [S]
truck_c = 714;     // 59' 6"                                         [W]
wheelb  = 102;     // 8' 6"                                          [W]
trucks  = [148.7, 148.7+truck_c];                                 // [d]
doors   = [244.5, 767.5];                                         // [d][P]
door_w  = 50;  door_t = 127.5;                                    // opening, top  [d]
x_joint = 20.5;    // fiberglass cab end to stainless body           [d]
z_belt  = [59, 79];                                               // mouldings     [P]
z_drip  = 131;     // roof to side seam                              [d]
win_z   = [87, 109.5];                                            // window frame  [P]
wins    = [[59,176.6], [318,436], [451.5,566], [582.5,699], [842,959.5]]; // frames, front to rear [d]
// Panes within a group, as fractions of its length: four panes, with a wide pillar in the middle
panes   = [[.02,.205], [.265,.45], [.55,.735], [.795,.98]];

floor_t = 2.0;                      // chassis thickness, mm
zf      = s(z_floor);
z_cb    = zf - floor_t;             // chassis underside, mm
z_coup  = 11.52;                    // coupler box seat, mm: Kadee-type box near NMRA height
z_piv   = 9.6;                      // truck pivot, mm: the center plate of the truck turns in a socket in the bolster
z_dip   = 7.0;                      // top of the truck frame under the bolster, mm: the frame arches up over the axles
z_bol   = 7.8;                      // underside of the bolster, mm
bowl_d  = s(22);                    // center plate                                [W]
ends_x  = [-s(buf), s(Lb+L_dia)];   // the two ends, for the couplers
boss    = [5.2, 10.0, 5.0];         // shell screw blocks in the doorways: width, inner edge from the centre, height, mm
y_scr   = 12.4;                     // shell screws, mm from the centre line: their heads must clear the skirt, whose inside is at 15.5
z_seat  = 6.8;                      // where the heads of the truck screws bear, mm

// ================= Body envelope =================
// A convex surface through measured points. The cross-section gives the half width at each height; the cab end is its
// outline in plan, scaled to that width and set back by the profile of the face. So the corners run smoothly into the sides
// and roof all the way up. body(g) moves every point by g along the surface normal, so the wall is even everywhere.
facet_deg = 4;                      // the curves turn by at most about this much from one facet to the next
sill_w = 57.5;                      // half width at the bottom of the skirt
sect = [[55.13,30],[sill_w,z_sill],[61.05,55],[61.53,57],[62.25,61],[63,79],[62.4,95],[58.4,131],[57.3,135.5],[55,140],[51.5,144],
        [46,147.8],[39.3,150.6],[30,152.9],[20,154.6],[10,155.65],[0,H]];
function halfw(z) = lookup(z, [for (i=[0:7]) [sect[i][1], sect[i][0]]]);
function unit(v) = v/norm(v);
function cr(a,b) = a[0]*b[1]-a[1]*b[0];
function turn(a,b) = abs(atan2(cr(a,b), a*b));
// Curve through points p with directions d: a parabola between each two. Gives [point, direction] at each step
function ctrl(a,da,b,db) = abs(cr(da,db))<1e-4 ? (a+b)/2 : a + da*cr(b-a,db)/cr(da,db);
function curve(p, d, more=[]) = concat([for (i=[0:len(p)-2])
    let(c=ctrl(p[i],d[i],p[i+1],d[i+1]), n=max(1, ceil(max(turn(d[i],d[i+1]), len(more)>0 ? more[i] : 0)/facet_deg)))
      for (j=[0:n-1]) let(t=j/n) [p[i]*(1-t)*(1-t)+c*2*t*(1-t)+p[i+1]*t*t, unit((c-p[i])*(1-t)+(p[i+1]-c)*t)]],
  [[p[len(p)-1], d[len(p)-1]]]);
sect_d = [for (i=[0:len(sect)-1]) i==0 ? unit(sect[1]-sect[0]) : i==len(sect)-1 ? [-1,0]
  : let(a=sect[i]-sect[i-1], b=sect[i+1]-sect[i]) unit(a*norm(b)/norm(a) + b*norm(a)/norm(b))];
// Profile of the face: how far back at height z, and the slope of that. It tucks under at the bottom and rounds into the roof
slope = 5;  z_brow = 133;  z_top = 154.6;
function brow(z) = let(t=(34-sqrt(1156-40*(z-z_brow)))/20) [3*t*(1-t)+22*t*t, (3+38*t)/(34-20*t)];
x_top = brow(z_top)[0] + 2*(H-z_top)*brow(z_top)[1];
function prof(z) = z<z_sill ? [slope+(z_sill-z)*3*slope/19, -3*slope/19]
  : z<59 ? [slope*pow((59-z)/19,3), -3*slope/19*pow((59-z)/19,2)]
  : z<z_brow ? [0,0] : z<z_top ? brow(z)
  : let(q=sqrt(max(0,(H-z)/(H-z_top))), m=brow(z_top)) [m[0]+(x_top-m[0])*(1-q), m[1]/max(q,1e-3)];
sect_c = curve(sect, sect_d, [for (i=[0:len(sect)-2]) abs(atan(prof(sect[i+1][1])[1])-atan(prof(sect[i][1])[1]))]);   // the face turns as well
// Cab end in plan, [back, out]: flat across the door, swept back, then round the corner into the side
plan_a = [0, 0, 12.5, 24, 90];
plan_c = curve([[0,0],[0,16],[2.53,34],[8.8,55.8],[17.4,63]], [for (a=plan_a) [sin(a),cos(a)]]);
// One side of the skin, moved out by g: rings from the middle of the face round to the side, then on to the blind end
function skin(g) = [for (c=sect_c) let(w=c[0][0]/63, z=c[0][1], dw=c[1][0]/63, dz=c[1][1], f=prof(z))
  if (w>0) for (i=[0:len(plan_c)]) let(q=plan_c[min(i,len(plan_c)-1)], a=q[0], d=q[1],
      n=unit([-d[1]*dz, d[0]*dz, d[1]*f[1]*dz + dw*(a[0]*d[1]-a[1]*d[0])]))
    [i==len(plan_c) ? s(Lb)+g : s(f[0]+w*a[0])+g*n[0], s(w*a[1])+g*n[1], s(z)+g*n[2]]];
module body(g=0, zb=s(z_sill)) {
  h = skin(g);  p = concat(h, [for (v=h) [v[0],-v[1],v[2]]], [[s(x_top),0,s(H)+g], [s(Lb)+g,0,s(H)+g]]);
  hull() intersection() {
    hull() polyhedron(p, [[for (i=[0:len(p)-1]) i]]);
    translate([-20,-50,zb]) cube([400,100,100]);
  }
}
// Outline at the bottom of the skirt, the narrowest place: what the chassis has to pass through
module foot2d(g) offset(delta=g) let(w=sill_w/63, h=[for (q=plan_c) [slope+w*q[0][0], w*q[0][1]]])
  polygon(concat([for (v=h) v], [[Lb,sill_w],[Lb,-sill_w]], [for (i=[len(h)-1:-1:1]) [h[i][0],-h[i][1]]])*s(1));
module cavity() {
  body(-wall, zf);
  translate([0,0,-1]) linear_extrude(zf+1+e) foot2d(-wall);
}

// ================= Helpers =================
module rrect(w, h, r) offset(r) offset(-r) square([w,h], center=true);
module rbox(x0, x1, z0, z1, r) translate([s((x0+x1)/2), s((z0+z1)/2)]) rrect(s(x1-x0), s(z1-z0), s(r));
// 2D shape (car-side view, mm) pushed through both walls, or one
module both_sides() rotate([90,0,0]) linear_extrude(60, center=true) children();
module one_side(k) translate([0,k*15,0]) rotate([90,0,0]) linear_extrude(30, center=true) children();
// 2D shape (across, up) pushed through the cab end, or the blind end
module on_front(depth=6) translate([-3,0,0]) rotate([90,0,90]) linear_extrude(3+depth) children();
module on_rear(depth=4)  translate([s(Lb)-depth,0,0]) rotate([90,0,90]) linear_extrude(depth+8) children();
module ring(t) difference() { offset(t) children(); children(); }
module inch(x, y, z) translate([s(x[0]),s(y[0]),s(z[0])]) cube([s(x[1]-x[0]),s(y[1]-y[0]),s(z[1]-z[0])]);
module side(k) scale([1,k,1]) children();

// ================= 2D outlines =================
module door_2d(d) rbox(d-door_w/2, d+door_w/2, z_floor, door_t, 2.5);
module door_win_2d(d) for (k=[-1,1]) rbox(d+k*12.6-7.3, d+k*12.6+7.3, 88, 121.5, 3);
module win_2d(w) rbox(w[0], w[1], win_z[0], win_z[1], 3);
function pane(w,i) = [w[0]+panes[i][0]*(w[1]-w[0]), w[0]+panes[i][1]*(w[1]-w[0])];
module pane_2d(w,i) let(p=pane(w,i)) rbox(p[0], p[1], win_z[0]+1.3, win_z[1]-1.3, 1.6);
// The traction motor air intake takes one pane of the middle group: the front one on the left side, the rear one on the right
function louver(k) = k<0 ? 0 : 3;
// Pane i of window group j on side k: 0 = glass, 1 = air intake, 2 = blank plate. And which side has which groups at all  (m2.scad)
function pane_kind(k,j,i) = j==2 && i==louver(k) ? 1 : 0;
function side_has(k,j) = true;
function rail_x(d,k) = d-door_w/2-4.5;                      // grab rail beside a door: ahead of it                (m2.scad)
module cabwin_2d() rbox(24, 49, 84, 119, 3);
module engineer_2d(in=0) translate([s(34.9),s(107)]) rrect(s(28-in),s(43.5-in),s(5));
module storm_2d() translate([0,s((52.3+131.8)/2)]) rrect(s(30.4), s(79.5), .3);
module storm_win_2d(in=0) translate([0,s(107.6)]) rrect(s(22-in), s(43.5-in), s(5));
module rear_door_2d() translate([0,s(90)]) rrect(s(31), s(80), s(2));
module rear_win_2d() translate([0,s(107)]) rrect(s(20), s(38), s(3));

// ================= Shell =================
module side_trim() intersection() {
  body(relief);
  union() {
    both_sides() {
      for (d=doors) ring(line) door_2d(d);
      ring(line) cabwin_2d();
      for (z=[83.6,119.4]) translate([s(26),s(z)-line/2]) square([s(z>100?36:32),line]);            // tracks of the sliding cab window
      difference() {
        for (z=concat(z_belt,[z_drip])) translate([s(x_joint),s(z)-line/2]) square([s(Lb-x_joint),line]);
        for (d=doors) offset(s(1.5)) door_2d(d);
      }
      rbox(28, 45, 122.5, 128.5, 1.5);                                                              // number plate, for a decal
      markers_2d();
      translate([s(26),s(68)-line/2]) square([s(24),line]);                                         // grab handle
      for (i=[0,1], x=[29,58]) let(c=trucks[i]+(i==0?-x:x)) rbox(c-4, c+4, z_sill, z_sill+4.5, .8);  // feet of the truck anchor brackets
      for (i=[0,1]) let(c=trucks[i]+(i==0?5:-5)) rbox(c-4, c+4, z_sill, z_sill+4.5, .8);            // and of the vertical dampers
    }
    for (k=[-1,1]) one_side(k) {
      for (j=[0:4]) if (side_has(k,j)) ring(line) win_2d(wins[j]);
      for (d=doors) translate([s(rail_x(d,k)),s(57)]) square([line,s(26)]);
    }
    translate([s(x_joint)-line/2,-50,0]) cube([line,100,100]);                                      // cab end joint, over the roof
    for (i=[-9:9]) translate([s(x_joint),i*1.2-line/2,s(140)]) cube([s(Lb-x_joint),line,20]);       // corrugated roof
  }
}
module markers_2d() rbox(72, 78, 117.5, 126.5, .5);                                                 // three marker lights        (m2.scad)
vents_x = [64,286,716,938];
module roof_vents() intersection() {                                                               // small intakes on the roof shoulders
  body(.6);
  for (x=vents_x, k=[-1,1]) translate([s(x),k*s(48),s(146)]) cube([s(22),s(8),12], center=true);
}
twin_light = true;                                          // false: none, for cars as delivered, or to glue on the round one, stl/m2_headlight
module headlight_mount_2d() if (twin_light) translate([0,s(z_sill)]) polygon([[-15.5,95.5],[15.5,95.5],[15.5,98],[10,104],[-10,104],[-15.5,98]]*s(1));
module headlight() if (twin_light) translate([s(.4),0,s(145.5)]) rotate([0,90,0]) linear_extrude(s(20)) rrect(s(11.5),s(18.5),s(2.5));          // two in one box      (m2.scad)
module headlight_cuts() if (twin_light) for (k=[-1,1]) translate([s(.4)-e,k*s(4.3),s(145.5)]) rotate([0,90,0]) cylinder(d=s(7.4), h=.45);
module on_roof() {}                                        // what stands on the roof                       (m2.scad)
module front_trim() {
  intersection() {
    body(relief);
    union() {
      on_front() {
        ring(line) engineer_2d();
        ring(line) storm_win_2d();
        for (k=[-1,1], y=[32,45]) translate([k*s(y),s(68.2)]) circle(d=s(10));                      // lamp bezels
        for (k=[-1,1]) translate([k*s(36),s(43.8)]) square([s(24),line], center=true);              // grab irons at the bottom
        translate([s(18.6)-line/2,s(63)]) square([line,s(36)]);                                     // handrail beside the door
        headlight_mount_2d();
      }
      for (z=z_belt) translate([-5,-50,s(z)-line/2]) cube([s(x_joint)+5,100,line]);
    }
  }
  headlight();
  // buffer beam, down to the bed so that it needs no support
  translate([-s(buf),-s(23),s(z_sill)]) cube([s(buf+7),s(46),s(9.5)]);
}
module rear_trim() {
  difference() {                                                                                    // diaphragm frame round the end door
    translate([s(Lb)-.2,-s(30),s(z_sill)]) cube([s(L_dia)+.2,s(60),s(143-z_sill)]);
    translate([s(Lb)-5,-s(17),s(z_floor)]) cube([12,s(34),s(83)]);
    translate([s(Lb)+1.0,-s(23),s(z_floor)]) cube([12,s(46),s(88)]);
  }
  translate([s(Lb)-.2,-s(17),s(z_floor)-.8]) cube([s(L_dia)+.2,s(34),.8]);                          // foot plate
}
module thresholds() for (d=doors, k=[-1,1]) translate([s(d),k*(s(halfw(z_floor))+.1),zf-.4]) cube([s(door_w+5),1.4,.8], center=true);
module front_cuts() {
  headlight_cuts();
  on_front() { storm_win_2d(2); engineer_2d(2); }
  difference() {
    on_front() { ring(line) storm_2d();                                                             // storm door outline
      ring(line) translate([-s(21.8),s(81)]) square([s(6.7)-line,s(43)], center=true); }            // locker for the safety chains
    body(-.35, 0);
  }
  for (k=[-1,1], y=[32,45]) {
    difference() { on_front() translate([k*s(y),s(68.2)]) circle(d=s(7)); body(-.35, 0); }
    on_front() translate([k*s(y),s(68.2)]) circle(d=1);                                             // for fibre or a small LED
  }
}
// openings for the coupler boxes, under the buffer beam and the diaphragm
module coupler_cuts() for (x=[-5, s(Lb)-4]) translate([x,-s(19),0]) cube([10,s(38),s(41.2)]);
// What the chassis seats against
module mounts() {
  intersection() {                                         // ledges along the walls; they stand out .7 mm, so they print without supports
    difference() { body(-wall+.3, zf); translate([-5,-14.85,0]) cube([400,29.7,100]); }
    for (w=wins) inch([w[0]+3,w[1]-3], [-70,70], [z_floor,z_floor+3.5]);
  }
  intersection() {                                         // screw blocks in the doorways
    body(-wall+.3, zf);
    for (d=doors, k=[-1,1]) side(k) translate([s(d)-boss[0]/2,boss[1],zf]) cube([boss[0],10,boss[2]]);
  }
}
module screw_holes() for (d=doors, k=[-1,1]) translate([s(d),k*y_scr,zf-e]) cylinder(d=screw_pilot, h=z_cb+screw_l-zf+.4);
// Ceiling, from photos of 9807, 9837 and M1 9547 (RESEARCH.md): a flat panel down the middle with lights across it, hanging a little
// below round coves that come down to the luggage racks. Lower and flat from one door pocket to the other; flat in the cab.
// Solid from here up to the roof. The panel starts in mid-air: print the shell with supports down the middle.
z_pan  = 138;  y_pan = 30;           // underside and half width of the panel          [P]
z_cov  = 141.3;  y_cov = 34;         // top of the coves, where the slanted edge of the panel meets them  [P]
r_cov  = 17;  y_wal = 55.2;          // radius of the coves; where they end, just inside the shell wall   [P]
z_vest = 130.5;  x_vest = 64;        // lower ceiling at the doors: height, and how far to each side      [P]
z_cabc = 130.5;
cab_x  = 50;                         // back of the cab
bays   = [[cab_x,doors[0]-x_vest], [doors[0]+x_vest,doors[1]-x_vest], [doors[1]+x_vest,Lb]];   // with the high ceiling
lamps  = concat([for (i=[0:2]) 87.5+33.7*i], [for (i=[0:10]) 337.5+33.7*i], [for (i=[0:2]) 861.5+33.7*i]);
seams  = [115.5, 366, 422, 478, 534, 590, 646, 875];                // joints of the cove panels
lamp_d = .36;                        // depth of the lights, mm: three layers
flat_x = concat([[-20,cab_x,z_cabc]], [for (d=doors) [d-x_vest,d+x_vest,z_vest]]);
cove_h = concat([[y_pan,z_pan],[y_cov,z_cov]], [for (a=[90:-6:0]) [y_wal-r_cov+r_cov*cos(a), z_cov-r_cov+r_cov*sin(a)]]);
module above_2d(up=0) translate([0,up]) scale(s(1))
  polygon(concat([[70,170],[-70,170]], [[-70,z_cov-r_cov]], [for (i=[0:len(cove_h)-1]) let(p=cove_h[len(cove_h)-1-i]) [-p[0],p[1]]], cove_h, [[70,z_cov-r_cov]]));
module along(x) translate([s(x[0]),0,0]) rotate([90,0,90]) linear_extrude(s(x[1]-x[0])) children();
module above(up=0) for (b=bays) along([b[0]-.5,b[1]+.5]) above_2d(up);
module above_flat(up=0) for (f=flat_x) inch([f[0],f[1]], [-80,80], [f[2]+up/s(1),170]);
// Lights and air grilles, sunk into the ceiling
module lamp(x, y, z) translate([s(x[0]),s(y[0]),s(z)-1]) cube([s(x[1]-x[0]),s(y[1]-y[0]),1+lamp_d]);
module grille(x, y, z, n) for (i=[0:n-1]) lamp(x, let(w=(y[1]-y[0])/n) [y[0]+w*i, y[0]+w*(i+.55)], z);     // slots along the car
module lights() {
  for (x=lamps) lamp([x-2.5,x+2.5], [-27,27], z_pan);
  for (x=[962,983]) lamp([x,x+4], [-15,15], z_pan);                            // at the blind end: two short lights with a grille between
  grille([968,981], [-15,15], z_pan, 8);
  for (d=doors) {
    for (k=[-1,1]) side(k) {
      lamp([d-12,d+12], [1.5,17], z_vest);                                     // two square panels in the middle, grilles beside them
      grille([d-12,d+12], [19,27], z_vest, 2);
      lamp([d-6,d+6], [29,50], z_vest);                                        // at the doors, and over the seats behind them
      for (i=[-1,1]) lamp([d+i*53-2.5,d+i*53+2.5], [25,48], z_vest);
    }
  }
  for (x=seams) along([x-.7,x+.7]) for (k=[-1,1]) scale([k,1]) intersection() { translate([s(y_cov+1),0]) square([20,60]); difference() { offset(delta=.1) above_2d(); offset(delta=-.25) above_2d(); } }
}
// Luggage rack in section (out, up). The real ones reach 16 in out and rise 18 degrees; these reach 11 in and rise 45, so that they print
// without supports. in: how far its slats are cut in, mm
module rack_2d(in=0) difference() {
  scale(s(1)) polygon([[58,111.5],[56.5,111.5],[45,123],[44,123],[44,126],[46,126],[46.4,124.5],[58,119]]);
  if (in>0) scale(s(1)) translate([0,-.1]) polygon([[58,105],[58,111.6],[56.5,111.6],[47,121.1],[47,105]]+[for (i=[0:4]) (i==0||i==4) ? [0,0] : [0,in/s(1)*1.414]]);
}
rack_x = [[52,bays[0][1]-1], [bays[1][0]+1,bays[1][1]-1], [bays[2][0]+1,1000]];
module racks() for (k=[-1,1]) side(k) for (x=rack_x) {
  along(x) rack_2d(.3);
  intersection() {                                                             // slats
    along(x) rack_2d();
    let(n=floor(s(x[1]-x[0])/1.4)) linear_extrude(60) union() { for (i=[0:n-1]) translate([s(x[0])+i*1.4,s(43)]) square([.8,8]); }
  }
}
module ceiling() intersection() {
  body(-wall+.2, zf);
  union() { difference() { union() { above(); above_flat(); } lights(); } racks(); }
}
module panes_3d() {
  // recessed field of each window group; panes cut right through, one of them a louver
  difference() { for (k=[-1,1]) one_side(k) for (j=[0:4]) if (side_has(k,j)) win_2d(wins[j]); body(-relief, 0); }
  for (k=[-1,1]) one_side(k) for (j=[0:4], i=[0:3]) if (side_has(k,j) && pane_kind(k,j,i)==0) pane_2d(wins[j],i);
  for (k=[-1,1]) difference() {
    one_side(k) intersection() { for (j=[0:4], i=[0:3]) if (pane_kind(k,j,i)==1) pane_2d(wins[j],i); for (z=[win_z[0]+2:3.1:win_z[1]]) translate([0,s(z)]) square([400,line]); }
    body(-relief-.35, 0);
  }
  both_sides() rbox(26, 47, 86, 117, 2.2);                 // cab side window
}
module shell() difference() {
  union() {
    difference() {
      union() { body(); side_trim(); roof_vents(); front_trim(); thresholds(); on_roof(); }
      cavity();
      panes_3d();
      both_sides() for (d=doors) door_2d(d);
      front_cuts();
      difference() { on_rear() ring(line) rear_door_2d(); translate([-20,-50,0]) cube([s(Lb)-.35+20,100,100]); }
      on_rear() rear_win_2d();
    }
    rear_trim();
    difference() {                                         // recessed door leaves
      intersection() { body(-.5, zf+e); both_sides() for (d=doors) offset(.15) door_2d(d); }
      body(-1.6, 0);
      both_sides() for (d=doors) door_win_2d(d);
      difference() { both_sides() for (d=doors) translate([s(d)-line/2,zf]) square([line,s(door_t-z_floor)]); body(-.9, 0); }
    }
    ceiling();
    mounts();
  }
  screw_holes();
  coupler_cuts();
}

// ================= Chassis =================
// Underfloor equipment. Lengthwise positions were solved from photos of 9773, 9818, 9837, 9861, 9945, 9946 and M3A 8023 with a camera fit that allows for
// how far in the boxes hang: the cars agree to about 5 in. What each part is, and how sure that is: docs/chassis_labels.pdf and RESEARCH.md.
z_cbi = s_in(z_cb);
module ebox(k, x, y, z0, z1=z_cbi+.5) side(k) inch(x, y, [z0,z1]);
module cabinet(k, x, zb, n=1, latch=0) {
  ebox(k, x, [18,49], zb);
  w = (x[1]-x[0]-2)/n;
  for (i=[0:n-1]) ebox(k, [x[0]+2+i*w, x[0]+i*w+w], [48,50.4], zb+2, 37.5);
  if (latch>0) for (i=[1:latch]) ebox(k, [x[0]+i*(x[1]-x[0])/(latch+1)-1, x[0]+i*(x[1]-x[0])/(latch+1)+1], [49,51.6], 32);
}
// Resistor grids behind mesh, in two bays: rows of insulators show through
module grids(k, x, zb=15) {
  ebox(k, x, [18,46.5], zb);
  xm = (x[0]+x[1])/2;
  for (p=[x[0],xm-1,x[1]-2]) ebox(k, [p,p+2], [40,50], zb);
  for (z=[zb,36.5]) ebox(k, x, [40,50], z, z+2);
  w = (x[1]-x[0])/2;
  for (b=[0,1], i=[0:7], z=[zb+4.3,zb+10.3,zb+16.3]) let(a=x[0]+b*w+4+i*6.2+(i>3?2:0)) ebox(k, [a,a+3.2], [46,48.8], z, z+3.6);
}
module mesh_box(k, x, zb) {
  ebox(k, x, [18,47.5], zb);
  for (p=[x[0],x[1]-2]) ebox(k, [p,p+2], [40,50], zb);
  for (z=[zb,36.5]) ebox(k, x, [40,50], z, z+2);
  for (i=[1:4]) ebox(k, x, [40,48.7], zb+i*4.4, zb+i*4.4+1.6);
}
module rod(a, b, d) hull() { translate(a*s(1)) sphere(d=d, $fn=24); translate(b*s(1)) sphere(d=d, $fn=24); }
module bar(a, b, w=1.1) hull() for (p=[a,b]) translate(p*s(1)) cube(w, center=true);
module ladder(k, x) side(k) {                          // just outside the reach of the wheels
  for (p=x) bar([p,50.5,42], [p,50.5,18]);
  for (z=[18,34]) bar([x[0],50.5,z], [x[1],50.5,z]);
}
// The low box at the left rear, well in from the side, under the duct: mesh in front, slanted at its front end, and sloped on top so that it prints without supports
module low_box(k, x, zb) {
  ebox(k, x, [12,27], zb);
  side(k) hull() { inch(x, [32,38.5], [zb,zb+9]); inch(x, [26,27], [zb,zb+19]); inch([x[0]-7,x[0]], [26,34], [zb,zb+1.5]); }
  for (p=[x[0],(x[0]+x[1])/2-1,x[1]-2]) ebox(k, [p,p+2], [36,41], zb, zb+9);
  for (z=[zb,zb+2.5,zb+5,zb+7.5]) ebox(k, x, [36,z==zb||z>zb+7?41:39.8], z, z+1.5);
}
// Air for the motors of the rear truck: a flat duct with a strap round it, tapering into a round pipe. The web above the pipe is not real
module motor_duct(k) side(k) {
  inch([619,638], [24,42], [28,z_cbi+.5]);  inch([628,637], [24,43.6], [26.6,z_cbi+.5]);
  hull() { inch([637,638], [24,42], [28,z_cbi+.5]); inch([662,663.5], [34,41], [31.5,z_cbi+.5]); }
  for (q=[[[661,38],[732,38]], [[732,38],[754,29]], [[754,29],[768,29]]]) {            // it goes round the head of the shell screw
    hull() for (v=q) translate([s(v[0]),s(v[1]),s(34)]) sphere(d=s(6), $fn=24);
    hull() for (v=q) inch([v[0]-1,v[0]+1], [v[1]-2,v[1]+2], [34,z_cbi+.5]);
  }
  hull() { inch([767,768], [26,32], [31,z_cbi+.5]); inch([780,781], [26,32], [29,z_cbi+.5]); }
}
// Both cars have the same trucks, steps, grids, blower, motor duct and low box. In between they differ. Even: as on 9818 (right) and 9946 (left).
// Odd: as on 9837, 9861 and 9945 (right) and 9773 (left).
module equipment(odd=false) {
  for (k=[-1,1]) { ladder(k, [207,230]);  grids(k, [262,373]);  ladder(k, [735,757]); }
  // right side, front to rear
  cabinet(1, [386,414], 25, latch=2);  ebox(1, [392,406], [30,47], 16);
  ebox(1, [419,438], [30,42], 24);  side(1) translate([s(428.5),s(42),s(31)]) rotate([-90,0,0]) cylinder(d=s(12), h=s(6));
  if (odd) {
    side(1) hull() { inch([440,490], [18,50], [21,z_cbi+.5]); inch([440,490], [18,45], [14.5,15.5]); }                     // panel with a curved foot
    ebox(1, [459,461.5], [49,51.6], 21, 35);                                                                              // its lever and two hooks
    for (x=[449,483]) ebox(1, [x,x+2], [49,51.6], 32, 38);
    ebox(1, [489,593], [18,46], 15);                                                                                      // long cabinet: two doors, further in
    for (x=[[492,565],[567,591]]) ebox(1, x, [45,47.8], 17, 37.5);
    ebox(1, [600,612], [30,49], 18);
    ebox(1, [778,789], [44,51], 24);                                                                                      // small box behind the step
  } else {
    cabinet(1, [441,512], 14, latch=3);
    mesh_box(1, [515,553], 16);
    ebox(1, [590,604], [30,49], 18);
  }
  cabinet(1, [624,683], 16);
  ebox(1, [694,732], [30,48], 32);
  // left side, front to rear
  ebox(-1, [382,416], [22,42], 36);                       // flat duct to the front truck, and its hopper
  side(-1) hull() { inch([415,441], [22,42], [36,z_cbi+.5]); inch([429,440], [22,42], [31,36]); }
  side(-1) translate([s(461.5),0,s(36.5)]) rotate([-90,0,0]) { cylinder(d=s(21), h=s(47)); translate([0,s(3),0]) cylinder(d=s(26), h=s(43)); }    // blower for the traction motors
  side(-1) inch([450.5,472.5], [10,47], [36.5,z_cbi+.5]);
  side(-1) hull() { inch([441,444], [43,45], [24,37]); inch([441,456], [43,45], [31,37]); }                                 // its guard, marked F-END
  if (odd) {
    ebox(-1, [476,486], [36,45], 25);  ebox(-1, [490,501], [34,43], 31);                                                    // valves
    bar([548,-48,42], [548,-48,16]);  ebox(-1, [545,551], [30,48.5], 32);
    mesh_box(-1, [579,616], 16);
  } else {
    for (x=[478,485]) bar([x,-41,42], [x,-41,24]);                                                                          // hoses
    ebox(-1, [497,549], [18,48], 17);  ebox(-1, [497,515], [18,50.4], 14);                                                  // white cabinet: a post, and a door with slots
    difference() { ebox(-1, [517,547], [47,50.4], 18, 37.5); for (x=[521:6:545]) ebox(-1, [x,x+2], [49,52], 31.5, 36); }
    ebox(-1, [553,559], [42,49], 30);                                                                                       // strap
  }
  motor_duct(-1);
  low_box(-1, [662,734], 11);
}
// What hangs from the body at each truck: the bolster with its air springs, dampers, anchor rods and their brackets.
// On the GSI G70 the truck frame turns under the bolster, and the anchor rods keep the bolster square to the body, so all this
// belongs to the chassis here. Layout from the exploded view and tables in DOT/FRA/ORD-96/01, pages A1-30 to A1-41 [W], shapes from photos.
// x is inches from the truck centre, toward the nearer end of the car.
y_rod = 55.3;  z_rod = 19.7;                                                                          // anchor rods: 2.81 m apart, .50 m up [W]
module lying(x, y, z, d) translate([s(x[0]),s(y),s(z)]) rotate([0,90,0]) cylinder(d=s(d), h=s(x[1]-x[0]));
module bolster() difference() {
  union() {
    translate([-2.6,-s(40),z_bol]) cube([5.2,s(80),z_cb-z_bol+.2]);
    translate([0,0,z_bol]) cylinder(d=bowl_d+2.9, h=z_cb-z_bol+.2);                                   // round the center bowl
    for (k=[-1,1]) translate([0,k*5.35,z_bol-.4]) cylinder(d=2.2, h=1);                               // side bearings, .4 above the frame
  }
  translate([0,0,z_bol-1]) cylinder(d=bowl_d+.5, h=z_piv-z_bol+1);
}
module truck_gear() {
  bolster();
  for (k=[-1,1]) side(k) {
    translate([0,s(40),s(26)]) cylinder(d=s(24), h=s(7)+.01);                                         // seat of the air spring, 80 in apart [W]
    translate([0,s(40),s(33)]) cylinder(d=s(18), h=z_cb-s(33)+.2);                                    // air spring: two bellows
    for (z=[33,37.3]) translate([0,s(40),s(z)]) { cylinder(d1=s(18), d2=s(22), h=s(1.2)); translate([0,0,s(1.2)]) cylinder(d=s(22), h=s(1.6)); translate([0,0,s(2.8)]) cylinder(d1=s(22), d2=s(18), h=s(1.2)); }
    difference() {                                                                                    // bracket at the end of the bolster, with a slot for the damper
      hull() { inch([-9,15], [38,55], [24,36]); inch([-9,11], [38,57], [17,34]); }
      inch([-7.5,-1.5], [52.5,60], [20,40]);
    }
    translate([s(-4.5),s(55.2),s(19)]) cylinder(d=s(4), h=s(12));                                     // vertical damper: body, rod and stud to the skirt
    translate([s(-4.5),s(55.2),s(19)]) cylinder(d=s(2.6), h=z_cb-s(19));
    inch([-8,-1], [50,57], [38,z_cbi+.5]);
    lying([10,19], y_rod, z_rod, 8);                                                                  // anchor rod and its bushings
    bar([47,y_rod,z_rod], [15,y_rod,z_rod]);
    lying([42.5,51.5], y_rod, z_rod, 9);
    for (x=[29,58]) inch([x-3,x+3], [46,52], [38,z_cbi+.5]);                                          // V bracket on the sill
    for (x=[29,58]) hull() { inch([x-3,x+3], [48,53.5], [36.5,39.3]); inch([44.5,49.5], [51,57], [19,23]); }
    inch([-17.5,-8], [39,42], [31,37]);  inch([-17.5,-13.5], [48,51], [33,z_cbi+.5]);                 // lateral damper, bolster to body
    translate([s(-15.5),s(39),s(35)]) rotate([-90,0,0]) cylinder(d=s(4), h=s(10));
    bar([-9,52,14], [-36,52,14], 1.3);  inch([-9,8], [48,54.2], [11.8,17.5]);                         // third-rail shoe beam and shoe
    inch([-35,-18], [50,61], [12,14.6]);
    bar([-36,50.5,14], [-36,50.5,42]);
  }
}
module at_truck(i) translate([s(trucks[i]),0,0]) scale([i==0?-1:1,1,1]) children();
// Steel structure under the cab end: outline (across, up) in inches
module pilot() {
  translate([s(13),0,0]) rotate([90,0,90]) linear_extrude(1.6) scale(s(1)) difference() {
    polygon([[-51,z_cbi+.5],[-49,34],[-44,24],[-33,24],[-28,6.6],[28,6.6],[33,24],[44,24],[49,34],[51,z_cbi+.5]]);
    translate([-19.3,13.5]) square([38.6,60]);
  }
  for (k=[-1,1]) side(k) hull() { inch([14,17], [24,27], [14,z_cbi+.5]); inch([14,34], [24,27], [z_cbi-1,z_cbi+.5]); }  // gussets
  for (k=[-1,1]) side(k) { bar([24,50,42], [24,50,27]); bar([39,50,42], [39,50,27]); inch([22.5,40.5], [46,56], [25.5,28.5]); } // steps
}
module chassis(odd=false) difference() {
  union() {
    translate([0,0,z_cb]) linear_extrude(floor_t) foot2d(-wall-clr);
    for (i=[0,1]) at_truck(i) truck_gear();
    equipment(odd);
    pilot();
    inch([236,776], [-7,7], [28,z_cbi+.5]);                 // centre spine: not on the real car, stiffens the floor
    for (n=[0,1]) let(x=ends_x[n]) intersection() {         // coupler pads
      translate([n==0 ? x : x-15, -5.2, z_coup]) cube([15,10.4,z_cb-z_coup+.2]);
      translate([0,0,z_coup-1]) linear_extrude(3) foot2d(-wall-clr);
    }
  }
  difference() {                                            // whatever reaches up inside the shell has to pass through the bottom of it
    translate([-20,-50,s(z_sill)-.25]) cube([400,100,10]);
    linear_extrude(30) foot2d(-wall-clr);
  }
  tip_sweep();                                              // room for pointed axles behind the brackets
  for (t=trucks) translate([s(t),0,z_piv-1]) cylinder(d=screw_pilot, h=6);
  for (n=[0,1]) translate([ends_x[n]+(n==0?9:-9),0,z_coup-1]) cylinder(d=screw_pilot, h=5);
  for (d=doors, k=[-1,1]) translate([s(d),k*y_scr,z_cb-1]) cylinder(d=screw_clear, h=5);
}

// ================= Interior =================
// One drop-in tray, printed flat on its floor without supports. Seats, partitions, motor air ducts and cabs,
// from the brochure's floor plan of the A car. Heights h are inches above the floor.
yw   = 14.6;                         // half width of the tray, mm: clears the shell's ledges
i_fl = .6;                           // floor, mm
part_t = .85;                        // partitions, mm: two lines of a 0.4 nozzle
sw   = 17;                           // seat width, inches: 19 in on the real car, less for the shell's thick walls
module at_floor(x=0) translate([s(x),0,zf]) children();
// Bench in section: depth out from the back, height. h: top of the back
function seat_p(h, r=0) = [[0,0],[0,h-r],[4.6-r,h-r],[5.6-r,h-8],[4.8-r,h-9],[6.5-r,18-r],[25,19-r],[27-r,17],[27-r,13],[21-r,7],[21-r,0]] * s(1);
// n seats side by side from the wall (or from skip seats in), back at x, facing dir. low: the aisle seat of a bench for three
module bench(x, dir, k, n, skip=0, low=false) at_floor(x) side(k) {
  translate([0,yw,0]) rotate([90,0,0]) scale([dir,1,1]) {
    for (i=[skip:n-1]) let(h = low && i==n-1 ? 36 : 44) {
      translate([0,0,i*s(sw)]) linear_extrude(s(sw)) polygon(seat_p(h, 1.1));
      translate([0,0,i*s(sw)+.23]) linear_extrude(s(sw)-.46) polygon(seat_p(h));
    }
    if (low) translate([0,0,(n-1)*s(sw)]) linear_extrude(.5) polygon(seat_p(44));
    translate([0,0,n*s(sw)-.1]) linear_extrude(.6) polygon([[2,0],[2,25],[20,25],[22,23],[19,12],[19,0]]*s(1));   // aisle end with armrest
  }
}
// Top of anything that reaches the ceiling: it follows the shell's ceiling, .4 mm below it
// and leaves the way up free for the luggage racks
module under_ceiling() difference() {
  body(-wall-.35, zf);
  above(-.4);  above_flat(-.4);
  for (k=[-1,1]) side(k) for (x=rack_x) along([x[0]-1.2,x[1]+1.2]) hull() { offset(delta=.35) rack_2d(); translate([0,20]) offset(delta=.35) rack_2d(); }
}
// Partition beside a door, between the wall and the aisle, with a pole at its edge and a frame for a poster
module partition(x, k) {
  at_floor(x) side(k) translate([-part_t/2,yw-s(36),0]) cube([part_t,s(36),40]);
  at_floor(x) side(k) translate([0,yw-s(36),0]) cylinder(d=1.4, h=40, $fn=32);
  at_floor(x) side(k) translate([-part_t/2-.3,yw-s(18.5),s(51)]) rotate([90,0,90]) linear_extrude(part_t+.6) ring(.5) square([s(22),s(28)], center=true);
}
module duct(x, k) at_floor() side(k) hull() {                // traction motor air, behind the louver
  translate([s(x[0]),yw-s(15),0]) cube([s(x[1]-x[0]),s(15),s(30)]);
  translate([s(x[0]+1),yw-s(8),0]) cube([s(x[1]-x[0]-2),s(8),60]);
}
module cab() {
  xb = cab_x-1.8;  yc = 17;                                 // rear wall; side walls of the two cabs, with the way to the storm door between
  for (k=[-1,1]) at_floor() side(k) {
    translate([s(xb)-part_t/2,s(yc),0]) cube([part_t,yw-s(yc),40]);
    difference() {
      translate([s(17),s(yc),0]) cube([s(xb-17),part_t,40]);
      translate([s(24),s(yc)-1,s(3)]) cube([s(17),3,s(72)]);                                          // cab doorway
    }
  }
  at_floor() {
    translate([s(xb)-part_t/2-.3,s(25.5),0]) translate([0,0,s(55)]) rotate([90,0,90]) linear_extrude(part_t+.6) ring(.5) square([s(14),s(26)], center=true);
    // engineer's desk, right side: sloped top, controller with its handle, display, side console with the door controls
    translate([0,s(50),0]) rotate([90,0,0]) linear_extrude(s(50-yc)) polygon([[6,0],[20,0],[20,26],[22.5,29],[22.5,32],[8,36],[6,36]]*s(1));
    translate([s(9.5),s(26),s(33)]) cube([s(5),s(16),s(10)]);
    hull() { translate([s(17.5),s(33),s(30)]) cylinder(d=s(6), h=s(7)); translate([s(15.5),s(39),s(30)]) cylinder(d=s(5), h=s(9)); }
    translate([s(17.5),s(24),s(30)]) cylinder(d=s(4), h=s(6));
    translate([s(17),yw-s(5),0]) cube([s(6),s(5),s(62)]);
    // seats: the engineer's, and a folding one on the other side
    translate([s(38),s(33),0]) { cylinder(d1=s(11), d2=s(15), h=s(16)); translate([-s(8),-s(9),s(15)]) cube([s(16),s(18),s(4)]); translate([s(4.5),-s(9),s(15)]) cube([s(3.5),s(18),s(21)]); }
    translate([s(33),-yw,0]) cube([s(14),s(18),s(18)]);
    translate([s(6),-s(50),0]) cube([s(9),s(33),s(34)]);
  }
}
rows = [[51,1],[84.5,1],[118,1],[151,1]];                    // ahead of door 1: backs to the cab
mid  = [[338,-1],[372,-1],[405.5,-1],[439,-1],[472.5,-1],[499.5,-1],[507,1],[538,1],[572,1],[605.5,1],[639,1],[672.5,1]];
back = [[859,-1],[892.7,-1],[926.4,-1],[960.1,-1],[993.8,-1]];
chair_space = false;                                         // true: no seats in front of the second door on the right, room for a wheelchair instead. Probably the even cars: they have the sign outside
// Lavatory of the odd cars, right rear corner. Place and size from the B car in the brochure, which has it on the other side; the side, the doors
// and the poster from photos of 9807 and M1 9547
lav_x = [932, 984.5];  lav_y = 20;
module lavatory() at_floor() {
  yl = s(lav_y);  xa = s(lav_x[0]);  xb = s(lav_x[1]);
  for (x=[xa,xb]) translate([x-part_t/2,yl-part_t/2,0]) cube([part_t,yw-yl+part_t/2,40]);
  translate([xa,yl-part_t/2,0]) cube([s(Lb)-xa,part_t,40]);
  translate([xa,yl,0]) cylinder(d=1.4, h=40, $fn=32);                          // post at the corner
  translate([xa-part_t/2-.3,s(35),s(55)]) rotate([90,0,90]) linear_extrude(1) ring(.5) square([s(18),s(30)], center=true);    // poster
  translate([0,yl-part_t/2+.1,0]) rotate([90,0,0]) linear_extrude(.4) {        // doors: lavatory, and a locker at the end
    difference() { translate([s(943),0]) square([s(22),s(76)]); translate([s(943)+.5,-1]) square([s(22)-1,s(76)+.5]); }
    difference() { translate([s(987),s(10)]) square([s(8),s(60)]); translate([s(987)+.45,s(10)+.45]) square([s(8)-.9,s(60)-.9]); }
    translate([s(946.5),s(36)]) circle(d=.7, $fn=16);                          // latch
    translate([s(954),s(62)]) square([s(8),.6], center=true);                  // sign
  }
  translate([xa,yl,0]) cube([s(12),yw-yl,s(32)]);                              // counter
  translate([s(971),yl,0]) cube([s(13),yw-yl,s(30)]);                          // toilet, with the housing behind it
  translate([s(964),s(35),0]) { cylinder(d1=s(9), d2=s(15), h=s(17)); translate([0,-s(7.5),0]) cube([s(9),s(15),s(17)]); }
}
function short(k,i) = i==(k<0 ? 4 : 7) ? 1 : 0;               // seats that the air ducts take from bench i on side k    (m2.scad)
module seats(lav=false) {
  for (r=rows) { bench(r[0], r[1], -1, 3, low=true); bench(r[0], r[1], 1, 2); }
  for (i=[0:len(mid)-1]) let(r=mid[i]) {
    bench(r[0], r[1], -1, 2, skip=short(-1,i));               // the ducts take one window seat on each side
    bench(r[0], r[1],  1, 3, skip=short(1,i), low=true);
  }
  // Behind the second door the bench for three is on the right in even cars and on the left in odd ones, opposite the lavatory
  let(k = lav ? -1 : 1) for (i=[0:4]) let(r=back[i]) { if (!lav || i<3) bench(r[0], r[1], -k, 2); bench(r[0], r[1], k, i==4?2:3, low=(i<4)); }
  if (lav) lavatory();
  for (d=doors, k=[-1,1]) {                                   // pairs with their backs to each doorway
    for (dir=[-1,1]) { if (!(chair_space && d==doors[1] && k==1 && dir==-1)) bench(d+dir*30.6, dir, k, 2); partition(d+dir*28.8, k); }
  }
}
module furniture(lav=false) { seats(lav);  duct([452,480], -1);  duct([538,565.5], 1);  cab(); }                                         // (m2.scad)
// Outline of the tray: it goes in through the bottom of the shell
module tray2d(g=0) intersection() { foot2d(-wall-.4); translate([0,-yw-g]) square([400,2*(yw+g)]); }
module interior(lav=false) difference() {
  union() {
    intersection() { furniture(lav); under_ceiling(); linear_extrude(100) tray2d(e); }
    translate([0,0,zf]) linear_extrude(i_fl) tray2d();
  }
  for (d=doors, k=[-1,1]) side(k) translate([s(d)-boss[0]/2-.4,boss[1]-.4,zf-1]) cube([boss[0]+.8,10,10]);   // screw blocks
  for (n=[0,1]) translate([ends_x[n]+(n==0?9:-9),0,zf-1]) cylinder(d=2.6, h=2.6);                              // coupler screws
  for (t=trucks) translate([s(t),0,zf-1]) cylinder(d=2.6, h=2.6);                                              // truck screws
}

// The tray is printed in two halves, cut square across between the two benches that stand back to back in the middle of the car.
// Only the floor crosses there. The front half is the same in even and odd cars.
x_half   = (mid[5][0] + mid[6][0])/2;
half_gap = 0;                                                // for a control in the checks
module half(front) intersection() {
  children();
  translate([front ? -10 : s(x_half)+half_gap,-50,0]) cube([front ? s(x_half)+10 : 300,100,100]);
}

// ================= Truck =================
// General Steel GSI G70, after the exploded view in DOT/FRA/ORD-96/01, page A1-30. One cast frame: it arches up over the axles, dips under
// the bolster, and has a cross member at each end. Equalizer beams hang below it on four pairs of coil springs. The bearings are inside the
// wheels, so the wheels are in plain view. Here all that is one piece, and the axles snap in from below.
// Origin: pivot at rail level. Printed upside down it stands on its arches and on the center plate.
tr_y = 6.45;                                                 // half width over the frame, mm: the wheels are 14.4 apart
x_spr = s(28.5);                                             // primary springs, motors   [W]
x_mot = s(31.8);  z_mot = s(17.35);
module mx() for (i=[-1,1]) scale([i,1,1]) children();
// Outline of one side of the frame, jd: see truck()
module frame_2d(xa) mx() offset(-.5) offset(.5) {
  polygon([[-.1,z_dip],[4.3,z_dip],[4.3+z_piv-z_dip,z_piv],[xa+1.9,z_piv],[xa+3.1,z_piv-.7],[xa+3.6,z_piv-1.9],[xa+3.6,2.9],[xa-3.6,2.9],
    [xa-3.6,6.7],[xa-4.1,7.2],[6.9,7.2],[4.9,5.1],[-.1,5.1]]);
}
module coil() for (n=[0:3]) translate([0,0,4.3+n*.75]) { cylinder(d1=1, d2=1.7, h=.3, $fn=32); translate([0,0,.3]) cylinder(d=1.7, h=.12, $fn=32); translate([0,0,.42]) cylinder(d1=1.7, d2=1, h=.34, $fn=32); }
// Tread brake: hangs from the frame and reaches out in line with the wheel. Its slanted top prints without support
module brake() {
  translate([5.7,0,0]) rotate([90,0,90]) linear_extrude(2.5) polygon([[tr_y-1,z_piv-.2],[tr_y,z_piv-.2],[8.5,7.35],[8.5,6.3],[7.9,5.8],[tr_y-1,5.8]]);
  translate([8.1,0,0]) rotate([90,0,90]) linear_extrude(.7) polygon([[7.3,8.35],[8.4,7.25],[8.4,6.5],[7.3,6.5]]);           // shoe, .4 or more clear of the wheel
}
// jd: diameter of what turns in it. grip: how much narrower than that the mouth is, so the axle snaps past it. land: height of the narrowest
// part, two or three layers so that it prints at full width; 0 = a sharp edge
module truck(jd=journal_d, grip=clip_grip, land=.25) {
  za = wheel_d/2;  xa = s(wheelb)/2;  r = jd/2+.15;  m = (jd-grip)/2;  fl = land > 0 ? sqrt(r*r-m*m)+land : r*.5;  st = 2.2;  rl = .7;       // st: sideframe thickness, rl: relief on it
  difference() {
    union() {
      for (k=[-1,1]) side(k) {
        translate([0,tr_y,0]) rotate([90,0,0]) linear_extrude(st) difference() {
          frame_2d(xa);
          for (i=[-1,1]) translate([i*xa,0]) {                                         // bearing, with a snap-in mouth
            translate([0,za]) circle(r=r);
            polygon([[-m,za],[-m,za-fl],[-r*1.12,2.8],[r*1.12,2.8],[m,za-fl],[m,za]]);
          }
        }
        translate([0,tr_y-rl,0]) rotate([90,0,0]) linear_extrude(st-rl) mx() polygon([[-.1,2.8],[9.9,2.8],[10.4,4.2],[10.5,7.4],[7.5,7.4],[6.5,6.6],[-.1,6.6]]);  // recessed behind the springs
        mx() for (j=[-1,1]) translate([x_spr+j*.87,tr_y-.86,0]) coil();
        intersection() {                                                               // equalizer beam, which rises to the top of the bearings
          translate([-20,0,0]) rotate([90,0,90]) linear_extrude(40) polygon([[tr_y-st,2.6],[tr_y,2.6],[tr_y,6.6],[tr_y-rl,7.4],[tr_y-st,7.4]]);
          translate([0,20,0]) rotate([90,0,0]) linear_extrude(40) mx() polygon([[-.1,2.6],[9.2,2.6],[10.1,3.2],[10.75,4.4],[10.75,7.4],[9.95,7.4],[9.95,5.2],[9.3,4.1],[-.1,4.1]]);
        }
        translate([-9.4,0,0]) rotate([90,0,90]) linear_extrude(18.8) polygon([[tr_y-rl-.1,4.8],[tr_y-rl,4.8],[tr_y,4.1],[tr_y-rl-.1,4.1]]);   // slanted top of the beam
        mx() brake();
      }
      translate([-5,-tr_y+1,4]) cube([10,2*tr_y-2,z_dip-4]);                           // middle of the frame, with the center plate
      translate([0,0,4]) cylinder(d=bowl_d, h=z_piv-4);
      translate([0,0,4]) cylinder(d=8, h=3.5);                                         // collar: ties the center plate to the frame round the screw head
      mx() {                                                                           // traction motors, gear cases, end cross members
        translate([x_mot,0,z_mot]) rotate([90,0,0]) { cylinder(r=2.6, h=5.4, center=true); cylinder(r=2.1, h=7.2, center=true); }
        translate([x_mot-1.8,-4.4,z_mot+1.3]) cube([3.6,8.8,z_piv-z_mot-1.3]);
        difference() {
          translate([xa-3,-.6,za+.8]) cube([5.9,3.6,z_piv-za-.8]);
          translate([xa,0,za]) rotate([90,0,0]) cylinder(r=2.2, h=20, center=true);
        }
        translate([xa+2.8,-tr_y,5.6]) cube([.8,2*tr_y,z_piv-1.9-5.6]);
      }
    }
    translate([0,0,-1]) cylinder(d=screw_clear, h=20);
    translate([0,0,-1]) cylinder(d=screw_head, h=1+z_seat);
  }
}

// ================= Wheels =================
// Tread and flange as on the R46 model (r46.scad), from which tread() is copied. Its wheels.stl fits these trucks too.
// Wheel, back face at z=0, flange first
module tread($fn=128) {
  cylinder(d1=wheel_d+.9, d2=wheel_d+1.4, h=.3);
  translate([0,0,.3]) cylinder(d=wheel_d+1.4, h=.3);
  translate([0,0,.6]) cylinder(d1=wheel_d+1.2, d2=wheel_d, h=.3);
  cylinder(d=wheel_d, h=2.6);
}
wheel_gap = 14.4;                                            // between the backs of the wheels
socket    = 2.1;                                             // depth of the recess in the back of each wheel: leaves .5 behind it
lobe      = .1;                                              // the recess grips the axle along three lines, and is this much wider between them: room for glue and air
// Dished plate, hub, and the end of the axle standing out of it. solid: without the recess, as when glued up
module wheel(solid=false) difference() {
  union() {
    difference() {
      tread();
      translate([0,0,1.9]) difference() { cylinder(d1=wheel_d-2.6, d2=wheel_d-1.4, h=.8); translate([0,0,-1]) cylinder(d=4.8, h=3); }
    }
    cylinder(d=2.4, h=2.9);
  }
  if (!solid) {
    translate([0,0,-1]) linear_extrude(1+socket) polygon([for (a=[0:3:357]) ((journal_d+axle_fit)/2 + lobe*(1-cos(3*a))/2)*[cos(a),sin(a)]]);
    translate([0,0,-e]) cylinder(d1=journal_d+.95, d2=journal_d+.25, h=.35);       // against the squashed first layer
  }
}
// Axle: both ends go into the recesses, down to the bottom, which sets the gauge. The dimples hold glue and clear a sagging recess
module axle() difference() {
  l = wheel_gap+2*socket;
  union() { cylinder(d1=journal_d-.6, d2=journal_d, h=.3); translate([0,0,.3]) cylinder(d=journal_d, h=l-.6); translate([0,0,l-.3]) cylinder(d1=journal_d, d2=journal_d-.6, h=.3); }
  for (z=[-1,l-.3]) translate([0,0,z]) cylinder(d=1.8, h=1.3);
}
// For one truck: 4 wheels and 2 axles
module wheels() {
  for (i=[0,1], j=[0,1]) translate([i*13, j*13, 0]) wheel();
  for (i=[0,1]) translate([26+i*7, 6.5, 0]) axle();
}
// The same for one truck, to screw together: 4 wheels and 2 hollow axles, from r46.scad. The axle butts against the backs of the
// wheels, which sets the gauge, and an M2 x 6 pan head self-tapping screw goes in through each wheel
module hollow_wheel() difference() {
  union() {
    difference() { tread(); translate([0,0,2.6+min(-.5,hub_out)]) cylinder(d=wheel_d-1.6, h=2); }
    cylinder(d=journal_d, h=2.6+hub_out);
  }
  translate([0,0,-1]) cylinder(d=wheel_hole, h=9);
}
module hollow_axle() difference() {
  cylinder(d=journal_d, h=wheel_gap);
  translate([0,0,-1]) cylinder(d=axle_bore, h=wheel_gap+2);
}
module wheels_hollow() {
  for (i=[0,1], j=[0,1]) translate([i*13, j*13, 0]) hollow_wheel();
  for (i=[0,1]) translate([26+i*6, 6, 0]) hollow_axle();
}
// Snap-on sleeves, which bring the bare axle of a bought wheelset up to the 3.6 mm that the regular truck takes.
// Two for each of two shaft sizes: 3/32 in, and 2.0 mm (marked with a notch in the rim). A slot along each lets it click over the axle.
sleeve_l = 13.8;                                             // wheels are 14.2 to 14.6 apart, back to back
module sleeve(d, notch=false) difference() {
  cylinder(d=3.6, h=sleeve_l);
  translate([0,0,-1]) cylinder(d=d+.15, h=20);
  translate([0,-(d-.3)/2,-1]) cube([5,d-.3,20]);
  if (notch) translate([-5,-.4,sleeve_l-.8]) cube([5,.8,2]);
}
module wheels_metal() for (i=[0,1]) { translate([0,i*7,0]) sleeve(metal_d); translate([7,i*7,0]) sleeve(2.0, true); }

// One wheelset as put together
module axle_rod(d, len, tip) rotate([90,0,0]) { cylinder(d=d, h=len-2*tip, center=true); for (k=[0,1]) mirror([0,0,k]) translate([0,0,len/2-tip-e]) cylinder(d1=d, d2=.1, h=tip+e); }
module wheelset() rotate([90,0,0]) {
  cylinder(d=journal_d, h=wheel_gap+1, center=true);
  for (k=[0,1]) mirror([0,0,k]) translate([0,0,wheel_gap/2]) wheel(solid=true);
}
// Screwed together, with the heads of the screws: 5 mm across and up to 1.7 high
module hollow_wheelset() rotate([90,0,0]) {
  cylinder(d=journal_d, h=wheel_gap, center=true);
  for (k=[0,1]) mirror([0,0,k]) translate([0,0,wheel_gap/2]) { hollow_wheel(); translate([0,0,.5]) cylinder(d=wheel_hole+.1, h=1); translate([0,0,2.6+hub_out-e]) cylinder(d=5, h=1.7+e); }
}
// The R46's: spacer tube, and filament with pointed ends, 25.6 mm
module r46_wheelset() {
  axle_rod(rod_d, 25.6, 1.5);
  rotate([90,0,0]) { cylinder(d=3.6, h=14.4, center=true); for (k=[0,1]) mirror([0,0,k]) translate([0,0,7.2]) tread(); }
}
// A bought one, for the checks: RP-25 code 110 wheels, 14.5 mm apart, on a straight shaft with 55 degree points 1.018 in apart
module metal_wheelset(d=metal_d, len=25.86) {
  axle_rod(d, len, len>21 ? d*.96 : .1);
  rotate([90,0,0]) for (k=[0,1]) mirror([0,0,k]) translate([0,0,7.25]) { cylinder(d=wheel_d+1.42, h=.75); cylinder(d=wheel_d, h=2.79); }
}
// What the ends of pointed axles sweep as a truck turns 13 degrees each way, plus .25 mm all round
module tip_sweep() for (t=trucks, i=[-1,1], k=[-1,1]) translate([s(t),0,0]) for (a=[-13:2.6:10.4]) hull() for (b=[a,a+2.6])
  rotate(b) translate([i*s(wheelb)/2,k*9.5,wheel_d/2]) rotate([-90*k,0,0]) { cylinder(d=metal_d+.5, h=1.4, $fn=24); cylinder(d1=metal_d+.5, d2=.6, h=3.7, $fn=24); }

// ================= Output =================
// tools/build.py works the three big parts out once, saves them exactly (nef3) in the folder pre, and reuses them for everything else.
// fresh: a part to work out again all the same, for the controls that change its size
pre = "";  fresh = "";
module the_shell()    if (pre=="" || fresh=="shell") shell(); else import(str(pre, "/shell.nef3"));
odd = false;                                                 // in the checks: the odd car, with its own chassis and interior
module the_chassis(odd=odd)  if (pre=="" || fresh=="chassis") chassis(odd); else import(str(pre, odd ? "/chassis_odd_lav.nef3" : "/chassis_even.nef3"));
module the_interior(lav=odd) if (pre=="" || fresh=="interior") interior(lav); else import(str(pre, lav ? "/interior_odd_lav.nef3" : "/interior_even.nef3"));
module trucks_on(a=0) for (i=[0,1]) translate([s(trucks[i]),0,0]) rotate(a) children();
module axles() for (i=[-1,1]) translate([i*s(wheelb)/2,0,wheel_d/2]) children();
module extras() {}                                           // parts on the outside of the shell                  (m2.scad)
module assembly() {
  color("silver") extras();
  color("silver") the_shell();
  color("#444") the_chassis();
  color("#a33") the_interior();
  trucks_on() { color("#333") truck(); color("#987") axles() wheelset(); }
}
// Whole car fused into one solid, for sharing and viewing. Parts overlap by a few hundredths of a
// millimetre so that they join, and the bearings are filled. Not meant to be taken apart.
module assembled() {
  the_shell();
  extras();
  translate([0,0,.02]) the_chassis();
  translate([0,0,-.01]) the_interior();
  trucks_on() translate([0,0,.03]) {
    truck();
    axles() { wheelset(); for (k=[-1,1]) translate([0,k*(tr_y-1.1),0]) rotate([90,0,0]) cylinder(d=journal_d+.6, h=1.2, center=true); }
  }
}
module diag() rotate(plate_angle) translate([-s(Lb)/2,0,0]) children();
if (part=="assembly")        assembly();
else if (part=="assembled")  assembled();
else if (part=="shell")      diag() translate([0,0,-s(z_sill)]) the_shell();
else if (part=="interior_front")    translate([0,0,-zf]) half(true) the_interior(false);     // both cars
else if (part=="interior_rear_even")     translate([-s(x_half),0,-zf]) half(false) the_interior(false);
else if (part=="interior_rear_odd_lav") translate([-s(x_half),0,-zf]) half(false) the_interior(true);
else if (part=="interior_even")   diag() translate([0,0,-zf]) the_interior();
else if (part=="interior_odd_lav") diag() translate([0,0,-zf]) the_interior(true);
else if (part=="chassis_even")    diag() rotate([180,0,0]) translate([0,0,-zf]) the_chassis();        // turned over: flat floor on the bed
else if (part=="chassis_odd_lav") diag() rotate([180,0,0]) translate([0,0,-zf]) the_chassis(true);
else if (part=="truck")      rotate([180,0,0]) translate([0,0,-z_piv]) truck();              // turned over as well
else if (part=="wheels")     wheels();
else if (part=="wheels_hollow") wheels_hollow();
else if (part=="save_shell")    render() shell();
else if (part=="save_chassis_even")  render() chassis();
else if (part=="save_chassis_odd_lav") render() chassis(true);
else if (part=="save_interior_even") render() interior();
else if (part=="save_interior_odd_lav") render() interior(true);
else if (part=="truck_metal")  rotate([180,0,0]) translate([0,0,-z_piv]) truck(metal_d, .23, 0);     // for bought wheelsets, straight on their axles
else if (part=="wheels_metal") wheels_metal();                                               // sleeves for bought wheelsets in the regular truck
// interference checks: each should come out empty
else if (part=="check_chassis")  intersection() { the_shell(); translate([0,0,-.02]) the_chassis(); }
else if (part=="check_insert")   intersection() { the_shell(); for (z=[1,3]) translate([0,0,-z]) the_chassis(); }
else if (part=="check_interior") intersection() { union() { the_shell(); the_chassis(); } translate([0,0,.02]) the_interior(); }
else if (part=="check_halves")   {                           // the halves make up the whole tray, no more and no less, with the even car's front in both
  difference() { the_interior(); half(true) the_interior(false); half(false) the_interior(); }
  difference() { half(true) the_interior(false); the_interior(); }
}
else if (part=="check_lower")    for (z=lower) intersection() { the_shell(); translate([0,0,-z]) the_interior(); }   // tray on its way up into the shell
else if (part=="check_swing")    for (a=swing) intersection() { union() { translate([0,0,.02]) the_chassis(); the_shell(); } trucks_on(a) running(); }
else if (part=="check_axles")    intersection() {
  if (gear=="metal" || gear=="flush") truck(metal_d); else truck();
  axles() on_axle();
}
else if (part=="check_sleeve")   intersection() {            // sleeves on their axles, between the wheels
  for (i=[0,1]) translate([i*20,0,0]) rotate([90,0,0]) translate([0,0,-sleeve_l/2]) sleeve(i==0 ? metal_d : 2.0);
  for (i=[0,1]) translate([i*20,0,0]) metal_wheelset(i==0 ? metal_d : 2.0);
}
else if (part=="check_screws")   intersection() {            // screws in place, with the way in for a screwdriver as wide as the head
  union() { the_shell(); the_chassis(); the_interior(); trucks_on() truck(); }
  union() {
    for (d=doors, k=[-1,1]) translate([s(d),k*y_scr,z_cb]) screw();
    for (t=trucks) translate([s(t),0,z_seat]) screw();
  }
}
else if (part=="check_glue")     intersection() {            // the axle, in both of its wheels. push: shifts it along, for the control
  translate([0,0,-socket+.01+push]) scale([1,1,(wheel_gap+2*socket-.02)/(wheel_gap+2*socket)]) axle();
  union() { mirror([0,0,1]) wheel(); translate([0,0,wheel_gap]) wheel(); }
}
push = 0;
head_d = 5;                                                  // for check_screws
// The core of the thread is thinner than its hole, so whatever this touches is really in the way
module screw() { cylinder(d=1.5, h=screw_l); translate([0,0,-20.02]) cylinder(d=head_d, h=20); }
lower = [5];  swing = [12];
gear = "printed";   // running gear in the checks: printed, hollow (with screws), r46 (pointed axles), metal (truck_metal), sleeve (bought ones in the regular truck), flush (NWSL)
module on_axle() {
  if (gear=="printed") wheelset();
  else if (gear=="hollow") hollow_wheelset();
  else if (gear=="r46") r46_wheelset();
  else if (gear=="flush") metal_wheelset(len=20.24);
  else metal_wheelset();
  if (gear=="sleeve") rotate([90,0,0]) cylinder(d=3.6, h=sleeve_l, center=true);
}
module running() { if (gear=="metal" || gear=="flush") truck(metal_d); else truck(); axles() on_axle(); }
