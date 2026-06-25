import { WebContainer } from "@webcontainer/api";

let webcontainerPromise: Promise<WebContainer> | null = null;

export async function getWebContainer() {
  console.count("getWebContainer called");

  if (!webcontainerPromise) {
    console.log("Booting WebContainer...");
    webcontainerPromise = WebContainer.boot();
  } else {
    console.log("Reusing existing WebContainer...");
  }

  return await webcontainerPromise;
}