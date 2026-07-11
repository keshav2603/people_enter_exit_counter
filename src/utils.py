def calculate_center(x1, y1, x2, y2):
    """Return the center point of a bounding box."""
    center_x = (x1 + x2) // 2
    center_y = (y1 + y2) // 2
    return center_x, center_y


def calculate_side(point, p1, p2):
    """
    Calculate which side of the line segment p1->p2 the point lies on.

    Returns:
        1 : Point is on one side of the line
        -1 : Point is on the opposite side
        0 : Point lies exactly on the line
    """
    x, y = point
    x1, y1 = p1
    x2, y2 = p2

    value = (x2 - x1) * (y - y1) - (y2 - y1) * (x - x1)

    if value > 0:
        return 1
    elif value < 0:
        return -1
    return 0
    

def on_segment(p,q,r):
    """
    Check if point q lies on the line segment pr.
    Assumes p, q, and r are collinear.
    """

    return (
        min(p[0], r[0]) <= q[0] <= max(p[0], r[0]) and
        min(p[1], r[1]) <= q[1] <= max(p[1], r[1])
    )

def segments_intersect(a,b,p1,p2):
    """
    check whether the segment ab interect with segment p1p2

    a: previous center
    b:current center
    p1: first endpoint of the counter line 
    p2: second endpoint fo the counter line 
    
    """
    o1 = calculate_side(p1, a, b)
    o2 = calculate_side(p2, a, b)

    o3 = calculate_side(a, p1, p2)
    o4 = calculate_side(b, p1, p2)

    # General case: each segment's endpoints lie on opposite sides of the other segment.
    if o1 != o2 and o3 != o4:
        return True

    # Special case: P1 lies exactly on segment AB.
    if o1 == 0 and on_segment(a, p1, b):
        return True

    # Special case: P2 lies exactly on segment AB.
    if o2 == 0 and on_segment(a, p2, b):
        return True

    # Special case: A lies exactly on segment P1P2.
    if o3 == 0 and on_segment(p1, a, p2):
        return True

    # Special case: B lies exactly on segment P1P2.
    if o4 == 0 and on_segment(p1, b, p2):
        return True

    # None of the intersection conditions were satisfied.
    return False
   