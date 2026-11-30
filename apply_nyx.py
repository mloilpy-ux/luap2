from pathlib import Path
import sys
b=Path(sys.argv[1])
def patch(path,old,new):
 p=b/path; s=p.read_text(); assert old in s,(path,old); p.write_text(s.replace(old,new,1))
def write(path,s):
 p=b/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
patch('build.gradle',"applicationId 'app.lawnchair'","applicationId 'app.nyxden.launcher'")
patch('build.gradle','"Lawnchair (Debug)"','"Nyx Den"')
patch('AndroidManifest-common.xml','android:icon="@drawable/ic_launcher_home"','android:icon="@drawable/nyx_mascot"')
patch('quickstep/AndroidManifest-launcher.xml','android:icon="@drawable/ic_launcher_home"','android:icon="@drawable/nyx_mascot" tools:replace="android:icon"')
patch('lawnchair/AndroidManifest.xml','<application>','''<application>
<activity android:name="app.lawnchair.nyx.NyxStyle" android:exported="true" android:label="Nyx Style" android:icon="@drawable/nyx_mascot" android:theme="@android:style/Theme.Material.NoActionBar"><intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter></activity>
<receiver android:name="app.lawnchair.nyx.NyxClock" android:exported="false" android:label="Nyx Clock"><intent-filter><action android:name="android.appwidget.action.APPWIDGET_UPDATE"/></intent-filter><meta-data android:name="android.appwidget.provider" android:resource="@xml/nyx_clock_info"/></receiver>''')
write('lawnchair/res/drawable/nyx_mascot.xml','''<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
<path android:fillColor="#20172F" android:pathData="M0,0H108V108H0Z"/>
<path android:fillColor="#B69AE8" android:pathData="M25,45 L13,13 Q34,12 45,35 L64,35 Q76,12 95,14 L83,48 Q94,72 76,84 Q54,99 32,84 Q13,70 25,45Z"/>
<path android:fillColor="#EC9CC4" android:pathData="M20,23 L38,39 L29,46Z M88,23 L70,39 L80,45Z"/>
<path android:fillColor="#88E0BB" android:pathData="M25,48 Q28,23 62,29 L54,36 L79,32 Q74,45 55,52 L47,43 L35,55Z"/>
<path android:fillColor="#21192C" android:pathData="M35,55 A5,7 0,1 0,45 55 A5,7 0,1 0,35 55 M64,55 A5,7 0,1 0,74 55 A5,7 0,1 0,64 55"/>
<path android:fillColor="#E6D8F7" android:pathData="M54,62 C29,62 33,84 54,85 C75,84 79,62 54,62Z"/>
<path android:fillColor="#21192C" android:pathData="M48,66 Q54,63 60,66 L54,73Z"/>
<path android:strokeColor="#21192C" android:strokeWidth="2" android:strokeLineCap="round" android:pathData="M54,72 V77 M44,76 Q49,82 54,77 Q59,82 64,76"/>
<path android:strokeColor="#F9D9F0" android:strokeWidth="2.5" android:pathData="M16,31 L24,28 M17,36 L25,33"/>
</vector>''')
write('lawnchair/res/drawable/nyx_widget_bg.xml','''<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="#ED21182F"/><corners android:radius="28dp"/><stroke android:width="1dp" android:color="#887B62A1"/></shape>''')
write('lawnchair/res/layout/nyx_clock.xml','''<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:orientation="horizontal" android:gravity="center_vertical" android:padding="12dp" android:background="@drawable/nyx_widget_bg">
<ImageView android:layout_width="56dp" android:layout_height="56dp" android:src="@drawable/nyx_mascot" android:contentDescription="Nyx"/>
<LinearLayout android:layout_width="0dp" android:layout_weight="1" android:layout_height="wrap_content" android:layout_marginStart="12dp" android:orientation="vertical">
<TextView android:layout_width="match_parent" android:layout_height="wrap_content" android:text="NYX DEN" android:textColor="#9AE4C0" android:textSize="11sp"/>
<TextClock android:layout_width="match_parent" android:layout_height="wrap_content" android:format12Hour="h:mm" android:format24Hour="HH:mm" android:textSize="32sp" android:textColor="#E8DCF8"/>
<TextClock android:layout_width="match_parent" android:layout_height="wrap_content" android:format12Hour="EEE, d MMM" android:format24Hour="EEE, d MMM" android:textColor="#C4A8EC" android:textSize="12sp"/>
</LinearLayout></LinearLayout>''')
write('lawnchair/res/xml/nyx_clock_info.xml','''<appwidget-provider xmlns:android="http://schemas.android.com/apk/res/android" android:minWidth="180dp" android:minHeight="80dp" android:initialLayout="@layout/nyx_clock" android:previewLayout="@layout/nyx_clock" android:resizeMode="horizontal|vertical" android:widgetCategory="home_screen" android:updatePeriodMillis="0"/>''')
write('lawnchair/src/app/lawnchair/nyx/NyxClock.java','''package app.lawnchair.nyx;
import android.appwidget.*;
import android.content.Context;
import android.widget.RemoteViews;
import com.android.launcher3.R;
public final class NyxClock extends AppWidgetProvider {
 public void onUpdate(Context c,AppWidgetManager m,int[] ids){for(int id:ids)m.updateAppWidget(id,new RemoteViews(c.getPackageName(),R.layout.nyx_clock));}
}''')
write('lawnchair/src/app/lawnchair/nyx/NyxStyle.java','''package app.lawnchair.nyx;
import android.app.*;
import android.os.Bundle;
import android.graphics.*;
import android.graphics.drawable.Drawable;
import android.widget.*;
import com.android.launcher3.R;
public final class NyxStyle extends Activity {
 private final int[][] colors={{0xff100c19,0xff46305b,0xff88e0bb},{0xff071717,0xff28564f,0xffa6e4d3},{0xff180a17,0xff713b59,0xfff0a3ce},{0xff000000,0xff222222,0xffc7b2ea}};
 private int chosen; private Bitmap art; private ImageView preview; private TextView status;
 private int dp(int x){return Math.round(x*getResources().getDisplayMetrics().density);}
 public void onCreate(Bundle b){super.onCreate(b);chosen=getPreferences(0).getInt("palette",0);ScrollView sc=new ScrollView(this);LinearLayout root=new LinearLayout(this);root.setOrientation(1);root.setPadding(dp(24),dp(40),dp(24),dp(32));root.setBackgroundColor(0xff171120);sc.addView(root);TextView title=new TextView(this);title.setText("NYX DEN / STYLE");title.setTextSize(26);title.setTextColor(0xffe6d7f8);root.addView(title);status=new TextView(this);status.setText("Выбери атмосферу");status.setTextColor(0xffa9dfca);root.addView(status);preview=new ImageView(this);preview.setScaleType(ImageView.ScaleType.FIT_CENTER);root.addView(preview,new LinearLayout.LayoutParams(-1,dp(360)));String[] names={"Moon violet","Mint night","Rose dusk","AMOLED"};for(int i=0;i<names.length;i++){final int n=i;Button btn=new Button(this);btn.setText(names[i]);btn.setOnClickListener(v->{chosen=n;getPreferences(0).edit().putInt("palette",n).apply();refresh();});root.addView(btn);}Button apply=new Button(this);apply.setText("Установить обои");root.addView(apply);apply.setOnClickListener(v->{apply.setEnabled(false);final Bitmap selected=art;new Thread(()->{try{WallpaperManager.getInstance(this).setBitmap(selected,null,true,WallpaperManager.FLAG_SYSTEM);runOnUiThread(()->{status.setText("Обои установлены");apply.setEnabled(true);});}catch(Exception e){runOnUiThread(()->{status.setText("Ошибка: "+e.getClass().getSimpleName());apply.setEnabled(true);});}}).start();});setContentView(sc);refresh();}
 private void refresh(){int[] p=colors[chosen];Bitmap b=Bitmap.createBitmap(1080,2400,Bitmap.Config.ARGB_8888);Canvas c=new Canvas(b);Paint q=new Paint(3);q.setShader(new LinearGradient(0,0,1080,2400,new int[]{p[0],p[1],p[0]},null,Shader.TileMode.CLAMP));c.drawRect(0,0,1080,2400,q);q.setShader(null);java.util.Random r=new java.util.Random(86);for(int i=0;i<100;i++){q.setColor(p[2]);q.setAlpha(25+r.nextInt(75));c.drawCircle(r.nextInt(1080),r.nextInt(2400),2+r.nextInt(5),q);}q.setAlpha(255);Drawable d=getDrawable(R.drawable.nyx_mascot);d.setBounds(340,930,740,1330);d.draw(c);q.setColor(p[2]);q.setTextSize(43);q.setTextAlign(Paint.Align.CENTER);c.drawText("N Y X   D E N",540,1430,q);art=b;preview.setImageBitmap(b);}
}''')
