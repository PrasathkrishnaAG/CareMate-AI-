import type { CapacitorConfig } from '@capacitor/cli';

const config: CapacitorConfig = {
  appId: 'com.caremate.ai',
  appName: 'CareMate AI',
  webDir: 'dist',
  server: {
    androidScheme: 'https',
  },
  plugins: {
    // Android & iOS native status bar and splash settings
  }
};

export default config;
