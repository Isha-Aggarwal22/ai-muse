import { Sandpack } from "@codesandbox/sandpack-react";

type Props = {
  code: string;
};

export default function ArtifactPreview({
  code,
}: Props) {

  const cleanCode = code
  .replace(/```tsx/g, "")
  .replace(/```jsx/g, "")
  .replace(/```typescript/g, "")
  .replace(/```ts/g, "")
  .replace(/```javascript/g, "")
  .replace(/```js/g, "")
  .replace(/```/g, "")
  .trim();
console.log("CLEAN CODE:");
console.log(cleanCode);
  return (
    <Sandpack
  template="react-ts"
  files={{
    "/App.tsx": cleanCode,
  }}
  options={{
    showNavigator: false,
    showTabs: false,
    showLineNumbers: true,
  }}
/>
  );
}