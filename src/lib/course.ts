import { db } from "@/lib/db"; 
import { TotalFilters } from "@/lib/types";

export async function getTotalCourses(): Promise<number> {
  return await db.course.count();
}

export async function getTotalFilteredCourses(filters: TotalFilters): Promise<number> {
  const { prefix, number, name } = filters;
  
  return await db.course.count({
    where: {
      prefix: prefix ? { equals: prefix } : undefined,
      number: number ? { equals: number } : undefined,
      name: name ? { contains: name, mode: 'insensitive' } : undefined,
    }
  })
}