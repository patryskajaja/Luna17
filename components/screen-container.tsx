import { SafeAreaView, View, type ViewProps } from "react-native";

export function ScreenContainer({ children, style, ...props }: ViewProps) {
  return (
    <View style={[{ flex: 1, backgroundColor: "#09070f" }, style]} {...props}>
      <SafeAreaView style={{ flex: 1 }}>{children}</SafeAreaView>
    </View>
  );
}
