"use server"
import { getTotalCourses, getTotalFilteredCourses } from "@/lib/course";
import { NextRequest } from "next/server";
import { TotalFilters } from "@/lib/types";

export async function GET(request: NextRequest) {
  try {
    const total = await getTotalCourses();
    return new Response(JSON.stringify({ total }), { status: 200 });
  } catch (error) {
    return new Response("Error fetching total courses", { status: 500 });
  }
}



export async function POST(request: NextRequest) {
  try {
    const body: TotalFilters | undefined = await request.json();

    if (!body) {
      return new Response(JSON.stringify({ total: await getTotalCourses() }), { status: 400 });
    }

    return new Response(JSON.stringify({ total: await getTotalFilteredCourses(body) }), { status: 200 });
  } catch(error) {
    console.log(error);
    return new Response("Error parsing POST request body", { status: 400 });
  }
}