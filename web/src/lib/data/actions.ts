"use server";

import { revalidatePath } from "next/cache";
import { captureToInbox } from "./index";

export async function captureAction(formData: FormData) {
  const text = String(formData.get("text") ?? "").trim();
  if (!text) return { ok: false, error: "Empty text." };
  await captureToInbox(text);
  revalidatePath("/inbox");
  revalidatePath("/");
  return { ok: true };
}
