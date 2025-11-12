// Use this as a template
"use server"

import { test } from "@/lib/test"

export async function GET(request: Request) {
  return new Response(test(), { status: 200 })
}

