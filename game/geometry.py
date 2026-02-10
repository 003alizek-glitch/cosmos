"""Utility functions for procedural geometry generation."""

import math
from panda3d.core import (
    GeomVertexFormat, GeomVertexData, GeomVertexWriter,
    Geom, GeomTriangles, GeomNode, NodePath, Vec3, Vec4
)


def make_sphere(name, radius=1.0, segments=16, rings=12, color=(1, 1, 1, 1)):
    """Create a procedural sphere mesh."""
    format = GeomVertexFormat.getV3n3c4()
    vdata = GeomVertexData(name, format, Geom.UHStatic)
    
    vertex = GeomVertexWriter(vdata, "vertex")
    normal = GeomVertexWriter(vdata, "normal")
    color_writer = GeomVertexWriter(vdata, "color")
    
    # Generate vertices
    for ring in range(rings + 1):
        phi = math.pi * ring / rings
        for seg in range(segments + 1):
            theta = 2 * math.pi * seg / segments
            
            x = radius * math.sin(phi) * math.cos(theta)
            y = radius * math.sin(phi) * math.sin(theta)
            z = radius * math.cos(phi)
            
            vertex.addData3(x, y, z)
            
            # Normal is just the normalized position for a sphere
            nx, ny, nz = x / radius, y / radius, z / radius
            normal.addData3(nx, ny, nz)
            
            color_writer.addData4(*color)
    
    # Create triangles
    prim = GeomTriangles(Geom.UHStatic)
    
    for ring in range(rings):
        for seg in range(segments):
            curr = ring * (segments + 1) + seg
            next_ring = (ring + 1) * (segments + 1) + seg
            
            # Two triangles per quad
            prim.addVertices(curr, next_ring, curr + 1)
            prim.addVertices(curr + 1, next_ring, next_ring + 1)
    
    geom = Geom(vdata)
    geom.addPrimitive(prim)
    
    node = GeomNode(name)
    node.addGeom(geom)
    
    return NodePath(node)


def make_cone(name, radius=1.0, height=2.0, segments=16, color=(1, 1, 1, 1)):
    """Create a procedural cone mesh pointing in +Y direction."""
    format = GeomVertexFormat.getV3n3c4()
    vdata = GeomVertexData(name, format, Geom.UHStatic)
    
    vertex = GeomVertexWriter(vdata, "vertex")
    normal = GeomVertexWriter(vdata, "normal")
    color_writer = GeomVertexWriter(vdata, "color")
    
    # Tip of the cone (at +Y)
    vertex.addData3(0, height, 0)
    normal.addData3(0, 1, 0)
    color_writer.addData4(*color)
    
    # Base vertices
    for i in range(segments + 1):
        theta = 2 * math.pi * i / segments
        x = radius * math.cos(theta)
        z = radius * math.sin(theta)
        
        vertex.addData3(x, 0, z)
        
        # Calculate normal (pointing outward and slightly up)
        slope = radius / height
        ny = slope / math.sqrt(1 + slope * slope)
        nr = 1 / math.sqrt(1 + slope * slope)
        normal.addData3(nr * math.cos(theta), ny, nr * math.sin(theta))
        
        color_writer.addData4(*color)
    
    # Base center
    base_center_idx = segments + 2
    vertex.addData3(0, 0, 0)
    normal.addData3(0, -1, 0)
    color_writer.addData4(*color)
    
    # Create triangles
    prim = GeomTriangles(Geom.UHStatic)
    
    # Side triangles
    for i in range(segments):
        prim.addVertices(0, i + 1, i + 2)
    
    # Base triangles
    for i in range(segments):
        prim.addVertices(base_center_idx, i + 2, i + 1)
    
    geom = Geom(vdata)
    geom.addPrimitive(prim)
    
    node = GeomNode(name)
    node.addGeom(geom)
    
    return NodePath(node)
